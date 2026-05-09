# Weather Data Pipeline: A Beginner's Big Data Engineering Project

## Table of Contents
- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup and Installation](#setup-and-installation)
- [Usage](#usage)
- [Results and Visualizations](#results-and-visualizations)
- [Future Enhancements](#future-enhancements)

## Project Overview
This project demonstrates a fundamental **Big Data Engineering pipeline** designed for beginners. It focuses on collecting, processing, and visualizing weather data from multiple global cities. The goal is to provide a hands-on experience with key concepts such as API integration, data storage in a columnar format (Parquet), distributed data processing (using PySpark), and data visualization.

## Architecture

```mermaid
graph TD
    A[Open-Meteo API] --> B(Python Ingestion Script)
    B --> C{Raw Data Lake (JSON)}
    C --> D[PySpark Transformation]
    D --> E{Processed Data Lake (Parquet)}
    E --> F[Python Visualization Script]
    F --> G[Visualizations (PNG)]
```

1.  **Data Source**: The [Open-Meteo API](https://open-meteo.com/) is used to fetch current weather and 7-day hourly forecasts. This API is chosen for its simplicity and lack of API key requirements, making it ideal for beginner projects.
2.  **Ingestion**: A Python script (`src/ingest.py`) is responsible for calling the Open-Meteo API for a predefined list of global cities and storing the raw JSON responses.
3.  **Raw Data Lake**: Raw JSON data is stored in the `data/raw/` directory. Each API response is saved as a separate JSON file, preserving the original structure.
4.  **Transformation**: A PySpark script (`src/transform.py`) reads the raw JSON files, flattens the nested hourly weather data, and transforms it into a structured format. The processed data is then saved in **Parquet** format, a highly efficient columnar storage format suitable for analytical queries.
5.  **Processed Data Lake**: The transformed Parquet data is stored in the `data/processed/` directory.
6.  **Visualization**: A Python script (`src/visualize.py`) reads the processed Parquet data, performs basic aggregations, and generates insightful plots using `matplotlib` and `seaborn`. These visualizations include temperature trends and average temperatures across cities.
7.  **Visualizations**: The generated plots (PNG images) are saved in the `output/` directory.

## Tech Stack
-   **Language**: Python 3.11
-   **Data Ingestion**: `requests` library
-   **Data Processing**: Apache Spark (via PySpark)
-   **Data Storage**: JSON (raw), Parquet (processed)
-   **Data Analysis & Visualization**: `pandas`, `matplotlib`, `seaborn`
-   **Dependency Management**: `pip`
-   **Version Control**: Git, GitHub

## Project Structure
```
weather-data-pipeline/
├── data/               # Local data lake
│   ├── raw/            # Raw JSON data from API
│   └── processed/      # Processed Parquet data
├── output/             # Generated visualization images
├── src/                # Source code for the pipeline
│   ├── ingest.py       # Fetches raw weather data
│   ├── transform.py    # Processes raw data with PySpark
│   └── visualize.py    # Generates visualizations
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Setup and Installation

To set up and run this project locally, follow these steps:

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/weather-data-pipeline.git
    cd weather-data-pipeline
    ```

2.  **Install Python dependencies**:
    It is recommended to use a virtual environment.
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Ensure Java 17 is installed**:
    PySpark requires a compatible Java Development Kit (JDK). This project was developed with OpenJDK 17. If you don't have it, you can install it using:
    ```bash
    sudo apt-get update
    sudo apt-get install -y openjdk-17-jdk
    ```
    Verify your Java version:
    ```bash
    java -version
    ```

## Usage

To run the entire data pipeline, execute the following commands from the project root directory:

1.  **Ingest Data**:
    ```bash
    python3 src/ingest.py
    ```
    This will fetch current weather data for the predefined cities and save it as JSON files in `data/raw/`.

2.  **Transform Data**:
    ```bash
    python3 src/transform.py
    ```
    This script will read the raw JSON data, process it using PySpark, and save the transformed data as Parquet files in `data/processed/weather_hourly_parquet/`.

3.  **Visualize Data**:
    ```bash
    python3 src/visualize.py
    ```
    This will generate plots based on the processed data and save them as PNG images in the `output/` directory.

Alternatively, you can run the entire pipeline sequentially:
```bash
python3 src/ingest.py && python3 src/transform.py && python3 src/visualize.py
```

## Results and Visualizations

After running the `visualize.py` script, two image files will be generated in the `output/` directory:

### 7-Day Temperature Forecast by City
![7-Day Temperature Forecast by City](output/temperature_trends.png)

This plot shows the hourly temperature forecast for the next 7 days for each of the selected cities, allowing for a comparison of temperature trends.

### Average Forecasted Temperature by City
![Average Forecasted Temperature by City](output/average_temp_by_city.png)

This bar chart displays the average forecasted temperature for each city over the 7-day period, providing a quick overview of relative warmth.

## Future Enhancements
-   **More Data Sources**: Integrate data from other weather APIs or historical weather datasets.
-   **Advanced Processing**: Implement more complex PySpark transformations, such as calculating daily averages, identifying extreme weather events, or joining with other datasets (e.g., population data).
-   **Real-time Streaming**: Adapt the pipeline to process real-time weather data using technologies like Apache Kafka and Spark Streaming.
-   **Data Warehousing**: Load the processed data into a data warehouse (e.g., PostgreSQL, Snowflake, BigQuery) for more robust analytical capabilities.
-   **Dashboarding**: Create an interactive dashboard using tools like Apache Superset, Tableau, or Power BI to visualize the data.
-   **Error Handling and Logging**: Implement more robust error handling and logging mechanisms.
-   **Containerization**: Dockerize the application for easier deployment and reproducibility.
