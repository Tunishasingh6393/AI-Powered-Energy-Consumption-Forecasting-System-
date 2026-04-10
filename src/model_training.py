import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from prophet import Prophet
import joblib
import os

def train_rf_model(X, y):
    """Train Random Forest model."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, shuffle=False
    )
    
    model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    # Predictions
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)
    
    print(f"RF Model - Test RMSE: {rmse:.2f}, R2: {r2:.4f}")
    
    return model, {'rmse': rmse, 'r2': r2}, X_test.index, y_test.values, y_pred

def train_prophet_model(df):
    """Train Prophet time-series model."""
    prophet_df = df[['load_kWh']].reset_index()
    prophet_df.columns = ['ds', 'y']
    
    model = Prophet(
        daily_seasonality=True,
        weekly_seasonality=True,
        yearly_seasonality=False  # Small data
    )
    model.fit(prophet_df)
    
    # In-sample evaluation
    future = model.make_future_dataframe(periods=0)
    forecast = model.predict(future)
    rmse = np.sqrt(mean_squared_error(prophet_df['y'], forecast['yhat']))
    
    print(f"Prophet Model - RMSE: {rmse:.2f}")
    
    os.makedirs('models', exist_ok=True)
    model.save('models/prophet_model.json')  # Prophet saves differently
    
    return model, {'rmse': rmse}

# Save models
def save_models(rf_model, prophet_model):
    joblib.dump(rf_model, 'models/rf_model.pkl')
    print("Models saved to models/")

if __name__ == "__main__":
    from data_preprocessing import preprocess, engineer_features
    df = preprocess('data/energy_consumption.csv')
    df_eng = engineer_features(df)
    
    features = ['temperature', 'humidity', 'hour', 'day_of_week', 'is_weekend', 'month', 'day', 'quarter', 'lag_1', 'lag_24']
    X, y = df_eng[features], df_eng['load_kWh']
    
    rf_model, rf_metrics, _, _, _ = train_rf_model(X, y)
    prophet_model, prophet_metrics = train_prophet_model(df_eng)
    
    save_models(rf_model, prophet_model)

