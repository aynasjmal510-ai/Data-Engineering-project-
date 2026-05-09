import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import glob

PROCESSED_DATA_DIR = "data/processed/weather_hourly_parquet"
OUTPUT_DIR = "output"

def visualize_data():
    # Read the processed Parquet data using Pandas (since it's small enough for this demo)
    # In a real big data scenario, you'd use Spark or a specialized tool
    if not os.path.exists(PROCESSED_DATA_DIR):
        print("Processed data not found.")
        return

    # Find all parquet files in the directory
    parquet_files = glob.glob(os.path.join(PROCESSED_DATA_DIR, "*.parquet"))
    if not parquet_files:
        print("No parquet files found.")
        return

    df = pd.concat([pd.read_parquet(f) for f in parquet_files])
    
    # Convert forecast_time to datetime
    df['forecast_time'] = pd.to_datetime(df['forecast_time'])
    
    # Create output directory
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Plot 1: Temperature Trends for all cities
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='forecast_time', y='temperature', hue='city')
    plt.title('7-Day Temperature Forecast by City')
    plt.xlabel('Date')
    plt.ylabel('Temperature (°C)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'temperature_trends.png'))
    print("Saved temperature trends plot.")

    # Plot 2: Average Temperature by City
    plt.figure(figsize=(10, 6))
    avg_temp = df.groupby('city')['temperature'].mean().sort_values()
    avg_temp.plot(kind='barh', color='skyblue')
    plt.title('Average Forecasted Temperature by City')
    plt.xlabel('Average Temperature (°C)')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'average_temp_by_city.png'))
    print("Saved average temperature plot.")

if __name__ == "__main__":
    visualize_data()
