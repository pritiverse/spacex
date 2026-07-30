# SpaceX Falcon 9 First-Stage Landing Prediction

This repository contains the full pipeline for a data science capstone project focused on predicting the landing success of SpaceX's Falcon 9 first-stage boosters. The project, completed as part of the IBM Data Science Professional Certificate, covers the entire data science lifecycle: from data collection and wrangling to exploratory analysis, interactive visualization, and predictive modeling.

**Author:** Pritika Kasinathan  
**Report:** `Data Science Capstone Project Report.pdf`

## Key Features
- **Data Collection**: Scripts to gather data from the SpaceX REST API and by scraping Wikipedia.
- **Data Wrangling**: Cleans, preprocesses, and engineers features from the raw data.
- **Exploratory Data Analysis (EDA)**: Generates static charts and performs SQL queries to uncover insights.
- **Interactive Visualizations**: Builds a geographic map with Folium and a dynamic dashboard with Plotly Dash.
- **Predictive Modeling**: Trains and evaluates four different classification models to predict landing success.

## Technologies Used
- **Data Manipulation & Analysis**: `pandas`, `numpy`, `sqlite3`
- **Data Visualization**: `matplotlib`, `seaborn`, `plotly`, `folium`
- **Web Scraping**: `requests`, `beautifulsoup4`
- **Machine Learning**: `scikit-learn`
- **Web Application**: `dash`

## Project Pipeline

Each stage is provided as both a runnable `.py` script **and** a completed, documented Jupyter notebook (`.ipynb`) with markdown explanations. Notebooks for stages 3, 4, 5, 6, and 8 include real, saved execution outputs (tables, charts, printed metrics) generated from `data/dataset_part_2.csv`. Notebooks 1 and 2 contain the real, working collection code but were authored in a sandbox without outbound internet access, so they carry a note instead of live output — see each notebook's execution-note cell. Notebook 7 is a Dash app and is meant to be run as a script, not executed top-to-bottom in a notebook (see its execution-note cell).

1.  **`01_data_collection_api.py` / `.ipynb`**: Fetches historical launch data from the SpaceX v4 API. *(Requires internet to execute)*
2.  **`02_data_collection_webscraping.py` / `.ipynb`**: Scrapes the Falcon 9 launch list from Wikipedia. *(Requires internet to execute)*
3.  **`03_data_wrangling.py` / `.ipynb`**: Cleans the data, handles missing values, and engineers features like `LandingOutcome` and `Year`. It produces `data/spacex_clean.csv` for analysis and `data/spacex_features.csv` for modeling.
4.  **`04_eda_visualization.py` / `.ipynb`**: Creates and saves static visualizations (scatter plots, bar charts) to the `images/` directory for EDA.
5.  **`05_eda_sql.py` / `.ipynb`**: Uses an in-memory SQLite database to perform SQL-based EDA and prints the results.
6.  **`06_folium_map.py` / `.ipynb`**: Generates an interactive HTML map (`spacex_map.html`) showing launch sites, success rates, and individual launch outcomes.
7.  **`07_plotly_dash_app.py` / `.ipynb`**: Launches a local web server with an interactive Plotly Dash dashboard for dynamic data exploration.
8.  **`08_predictive_analysis.py` / `.ipynb`**: Trains, tunes, and evaluates four machine learning models. It saves a model comparison chart and a confusion matrix for the best-performing model.

> **Note on Data Source:** The primary dataset used for analysis (stages 3-8) is `data/dataset_part_2.csv`. This is a pre-cleaned, 90-row dataset of real Falcon 9 launches provided by the IBM/Coursera Applied Data Science Capstone. It mirrors the data that would be produced by the collection scripts.

## How to Run This Project

1.  **Prerequisites**:
    - Python 3.8+
    - `pip` for package installation

2.  **Installation**:
    Clone the repository and install the required packages. It is recommended to use a virtual environment.
    ```bash
    git clone <YOUR_REPO_URL>
    cd repo_final
    pip install -r requirements.txt
    ```
    *(Note: A `requirements.txt` file should be created containing all necessary libraries like pandas, scikit-learn, etc.)*

3.  **Execution**:
    Run the scripts sequentially from the root of the project directory.
    ```bash
    # Step 1: Data Wrangling (uses the provided dataset)
    python 03_data_wrangling.py

    # Step 2: Exploratory Data Analysis
    python 04_eda_visualization.py
    python 05_eda_sql.py

    # Step 3: Interactive Visualizations
    python 06_folium_map.py
    python 07_plotly_dash_app.py

    # Step 4: Predictive Modeling
    python 08_predictive_analysis.py
    ```

## Results and Analysis

The analysis of 90 Falcon 9 launches yielded several key insights.

### Key Findings from EDA

- **Launch Site Performance**: Success rates vary by site, with KSC LC-39A and VAFB SLC-4E showing higher success rates (77.3% and 76.9%, respectively) than CCAFS SLC-40 (60.0%).
- **Orbit Difficulty**: Landing success is highly dependent on the target orbit. High-energy orbits like GTO have a significantly lower success rate (52%) compared to LEO missions.

  !Success Rate by Orbit

- **Yearly Improvement**: SpaceX has shown a clear trend of improving its landing success rate over the years, reaching over 84% by 2020.

### Predictive Modeling Performance

Four classification models were trained to predict landing success. After hyperparameter tuning with 5-fold cross-validation, Logistic Regression and K-Nearest Neighbors emerged as the top performers on the holdout test set.

!Model Comparison

Logistic Regression was chosen as the final model due to its strong performance and high interpretability. The confusion matrix below shows its performance on the test set, where it correctly predicted all successful landings.

!Confusion Matrix

**Final Model Accuracy (Test Set): 83.3%**
