import pandas as pd
import numpy as np

def preprocess(df_path):
    """
    Complete preprocessing pipeline.
    
    Args:
        df_path (str): Path to CSV file
    
    Returns:
        pd.DataFrame: Cleaned dataframe
    """
    df = pd.read_csv(df_path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df.set_index('timestamp', inplace=True)
    
    # Handle missing values
    df.fillna(method='ffill', inplace=True)
    
    # Type conversions
    df['hour'] = df['hour'].astype(int)
    df['day_of_week'] = df['day_of_week'].astype(int)
    df['is_weekend'] = df['is_weekend'].astype(int)
    
    return df

def engineer_features(df):
    """
    Add domain-specific features for energy forecasting.
    """
    df = df.copy()
    df['month'] = df.index.month
    df['day'] = df.index.day
    df['quarter'] = df.index.quarter
    
    # Lag features (very important for time series)
    df['lag_1'] = df['load_kWh'].shift(1)
    df['lag_24'] = df['load_kWh'].shift(24)  # Same hour previous day
    
    df.dropna(inplace=True)
    return df

# Example usage
if __name__ == "__main__":
    df = preprocess('data/energy_consumption.csv')
    df = engineer_features(df)
    print(df.head())
    print(f"Features added: {list(df.columns)}")

