# Co2_TSF: Time Series Forecasting for CO2 Levels

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-blue?logo=github)](https://github.com/vanhdev-web/Co2_tsf)

## Project Description

This project focuses on time series forecasting to predict CO2 levels.  It utilizes historical CO2 data to train machine learning models and forecast future CO2 concentrations. The repository includes two primary approaches: direct forecasting and recursive forecasting. The data analysis and reporting is facilitated by YData profiling.
## Table of Contents

. [Dataset Overview](#dataset-overview)  
. [Features and Functionality](#features-and-functionality)  
. [Technology Stack](#technology-stack)  
. [Prerequisites](#prerequisites)  
. [Installation Instructions](#installation-instructions)  
. [Usage Guide](#usage-guide)  
. [Data](#data)  
. [CO2 Report.html Details](#co2-reporthtml-details)  
. [Contributing Guidelines](#contributing-guidelines)  
. [License Information](#license-information)  
. [Contact/Support Information](#contactsupport-information)


## Dataset Overview
* Dataset overview  
![ảnh demo](https://drive.google.com/uc?export=view&id=17OJbAbSOiLTIDurb-7ccD0m099f_eFuJ)


* Samples   
![ảnh demo](https://drive.google.com/uc?export=view&id=1GwBxuCaMg6BReEYBUIy9BZAvaY0D6Z4k)


* Variables  
![ảnh demo](https://drive.google.com/uc?export=view&id=1jNIMXlYMTkONe0ms3yGZO_VoiP9-R4ur)  
![ảnh demo](https://drive.google.com/uc?export=view&id=1eM_DpI43Y2NMYBABU8nYo5NcSwKUhN2d)


* Co2 by Time  
![ảnh demo](https://drive.google.com/uc?export=view&id=145XDppIOIE9FpP5uExXmixVd3XMrr2-t)


* Prediction Co2 by Time  
* ![ảnh demo](https://drive.google.com/uc?export=view&id=1DgViqEl_X_jGJXJfZkqbgU8TIuf3KAOg)

## Features and Functionality

*   **Data Interpolation:** Handles missing values in the CO2 dataset using linear interpolation.
*   **Direct Time Series Forecasting:** Predicts multiple future CO2 levels directly using a Linear Regression model.
*   **Recursive Time Series Forecasting:** Predicts CO2 levels recursively, using the previous prediction as input for the next.
*   **Model Evaluation:** Calculates and reports Mean Squared Error (MSE), Mean Absolute Error (MAE), and R-squared (R2) scores to evaluate model performance.
*   **Data Visualization:** (Commented out in `recursive_tsf.py`, but included for demonstration) Visualizes the training data, test data, and model predictions using Matplotlib.
*   **YData Profiling Report:** Generates an HTML report (`CO2 Report.html`) containing an in-depth analysis of the dataset.

## Technology Stack

*   **Python:** Core programming language
*   **Pandas:** Data manipulation and analysis
*   **Scikit-learn:** Machine learning library for model training and evaluation (Linear Regression, Decision Tree Regressor)
*   **Matplotlib:** Data visualization (commented out in code)
*   **YData Profiling:** Automated Exploratory Data Analysis (EDA) and report generation
*   **Bootstrap:** Styling for the report


## Prerequisites

Before running the code, ensure you have the following installed:

1.  **Python:**  (>=3.6)

2.  **Pip:** Python package installer

3.  **Required Python Packages:**

    Install the necessary libraries using pip:

    ```bash
    pip install pandas scikit-learn matplotlib ydata-profiling
    ```

## Installation Instructions

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/vanhdev-web/Co2_tsf.git
    cd Co2_tsf
    ```

2.  **Install Dependencies**
    (if not already installed in the prequisites).

## Usage Guide

The repository contains two main scripts for time series forecasting: `direct_tsf.py` and `recursive_tsf.py`.

### 1.  Data Profiling:

To generate an HTML report of the data statistics for the data run, add the following to the `recursive_tsf.py` file.

```python
from ydata_profiling import ProfileReport
data = pd.read_csv("co2.csv")
profile = ProfileReport(data, title="Co2_TSF", explorative=True)
profile.to_file("CO2 Report.html")

```

This will create the file `CO2 Report.html` which gives full details on the statistics of the `co2.csv` file.

### 2.  Recursive Time Series Forecasting (`recursive_tsf.py`):

This script implements a recursive forecasting approach.

1.  **Run the script:**

    ```bash
    python recursive_tsf.py
    ```

2.  **Observe the results:**

    The script will output the MSE, MAE, and R2 scores for the model's predictions. Additionally, it simulates a deployment scenario, predicting CO2 levels for the next 10 weeks.

### 3. Direct Time Series Forecasting (`direct_tsf.py`)

This script implements a direct forecasting approach and produces multiple CO2 level predictions at once.

1.  **Run the script:**

    ```bash
    python direct_tsf.py
    ```

2.  **Observe the results:**
The script will output the MSE, MAE, and R2 scores for each target week.

## Data

The project uses a `co2.csv` file, which contains the time series data for CO2 levels.  The code assumes this file is located in the same directory as the Python scripts.  The `recursive_tsf.py` uses the ydata_profiling library to generate the HTML data profile of the CSV file.

## CO2 Report.html details:

The `CO2 Report.html` file provides a comprehensive overview of the `co2.csv` dataset. It includes sections on:

*   **Overview:** Dataset statistics and alerts.
*   **Variables:** Detailed analysis of each variable (time, co2).
*   **Interactions:** Bivariate analysis between variables.
*   **Missing Values:** Visualizations of missing data patterns.
*   **Sample:** First and last rows of the dataset.

The html report can be easily shared with other colleagues and allows for a deeper dive into the data.

## Contributing Guidelines

Contributions to this project are welcome! To contribute:

1.  Fork the repository.
2.  Create a new branch for your feature or bug fix.
3.  Implement your changes.
4.  Test your changes thoroughly.
5.  Submit a pull request with a clear description of your changes.

## License Information

License information is not specified within this repository. All rights are reserved unless otherwise specified.

## Contact/Support Information

For questions or support, please contact the repository owner through GitHub or via email.
```
