import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

def run_prophet_forecast(df, periods=30):
    """
    df must have 'timestamp' and 'energy_consumption' columns
    """
    # 1. Prepare data for Prophet (It strictly requires 'ds' and 'y' names)
    prophet_df = df[['timestamp', 'energy_consumption']].rename(
        columns={'timestamp': 'ds', 'energy_consumption': 'y'}
    )
    
    # 2. Initialize and fit the model
    model = Prophet(yearly_seasonality=True, daily_seasonality=True)
    model.fit(prophet_df)
    
    # 3. Create future dates
    future = model.make_future_dataframe(periods=periods)
    
    # 4. Predict
    forecast = model.predict(future)
    
    # 5. Plotting the results
    fig1 = model.plot(forecast)
    plt.title("Energy Consumption Forecast")
    plt.show()
    
    return forecast

if __name__ == "__main__":
    # Test block
    print("Forecasting module ready.")