import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from prophet import Prophet
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os
from src.forecasting import run_prophet_forecast


# Set style for plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def load_data():
    """Load the energy consumption dataset."""
    df = pd.read_csv('data/energy_consumption.csv')
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df.set_index('timestamp', inplace=True)
    print("Dataset loaded successfully!")
    print(df.head())
    print(f"Dataset shape: {df.shape}")
    return df

def preprocess_data(df):
    """Preprocess the data: handle missing values, encode categoricals."""
    df = df.copy()
    df.fillna(method='ffill', inplace=True)  # Forward fill missing
    df['hour'] = df['hour'].astype(int)
    df['day_of_week'] = df['day_of_week'].astype(int)
    df['is_weekend'] = df['is_weekend'].astype(int)
    return df

def feature_engineering(df):
    """Add time-based features."""
    df = df.copy()
    df['month'] = df.index.month
    df['day'] = df.index.day
    df['quarter'] = df.index.quarter
    df['lag_1'] = df['load_kWh'].shift(1)
    df['lag_24'] = df['load_kWh'].shift(24)  # Previous day same hour
    df.dropna(inplace=True)
    return df

def train_random_forest(df):
    """Train Random Forest model."""
    features = ['temperature', 'humidity', 'hour', 'day_of_week', 'is_weekend', 'month', 'day', 'quarter', 'lag_1', 'lag_24']
    X = df[features]
    y = df['load_kWh']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=False)
    
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)
    
    print(f"Random Forest - RMSE: {rmse:.2f}, R2: {r2:.4f}")
    
    # Plot
    plt.figure(figsize=(12, 6))
    plt.plot(y_test.values, label='Actual')
    plt.plot(y_pred, label='Predicted')
    plt.title('Random Forest: Actual vs Predicted')
    plt.legend()
    plt.savefig('outputs/rf_predictions.png')
    plt.close()
    
    return model, rmse, r2

def train_prophet(df):
    """Train Prophet model for time series forecasting."""
    prophet_df = df[['load_kWh']].reset_index()
    prophet_df.columns = ['ds', 'y']
    
    model = Prophet(daily_seasonality=True, weekly_seasonality=True)
    model.fit(prophet_df)
    
    # Future forecast
    future = model.make_future_dataframe(periods=168, freq='H')  # 7 days ahead
    forecast = model.predict(future)
    
    rmse = np.sqrt(mean_squared_error(prophet_df['y'], forecast['yhat'][:len(prophet_df)]))
    
    print(f"Prophet - RMSE: {rmse:.2f}")
    
    # Plot
    fig = model.plot(forecast)
    fig.savefig('outputs/prophet_forecast.png')
    plt.close(fig)
    
    return model, forecast, rmse

def main():
    """Main execution function."""
    os.makedirs('outputs', exist_ok=True)
    
    # Load and prepare data
    df = load_data()
    df = preprocess_data(df)
    df = feature_engineering(df)
    forecast_results = run_prophet_forecast(df)
    
    # Train models
    rf_model, rf_rmse, rf_r2 = train_random_forest(df)
    prophet_model, forecast, prophet_rmse = train_prophet(df)
    
    print("\nProject completed successfully!")
    print("Check 'outputs/' for visualizations.")
    print("Metrics:")
    print(f"Random Forest RMSE: {rf_rmse:.2f}, R2: {rf_r2:.4f}")
    print(f"Prophet RMSE: {prophet_rmse:.2f}")

if __name__ == "__main__":
    main()

