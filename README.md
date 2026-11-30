# Urban Air Quality Early Warning Analysis



## Project Overview

This project analyses urban air pollution and weather conditions across cities worldwide. It identifies pollution patterns, assesses exposure risks, and develops a machine-learning-based early warning system.



## Project Objectives

The project analyses air pollution across cities and countries; examines pollutant concentrations and weather relationships; investigates temporal and geographical patterns; assesses data quality, missingness, and spatial coverage bias; predicts future AQI categories; identifies elevated-risk cities; and develops stakeholder recommendations.



## Dataset

Source: OpenWeather weather and air pollution dataset.



The supplied CSV contains 128,323 observations and 88 columns. Its exact size is 84,810,447 bytes (about 80.9 MiB). There are 597 unique GeoNames city IDs (599 distinct `city_name` strings), 209 countries, and 5 continents. The period is 24 April 2026 to 29 November 2026.



Pollutants include PM2.5, PM10, NO2, O3, SO2, CO and NH3. Weather variables include temperature, humidity, pressure, wind speed and wind direction.



The original dataset is not included because of its size. Obtain it separately under the applicable source terms before reproducing the analysis.



## Methodology

The workflow covers data ingestion and preprocessing, data quality and missingness assessment, spatial coverage and location-bias analysis, temporal and geographical analysis, pollutant and weather relationships, city hotspot identification, future AQI prediction, model evaluation, high-pollution warning assessment, and stakeholder recommendations.



## Machine Learning Results



| Metric | Baseline | Random Forest |

|---|---:|---:|

| Accuracy | 71.99% | 72.20% |

| Macro Precision | 64.22% | 64.30% |

| Macro Recall | 63.97% | 64.21% |

| Macro F1 | 64.09% | 64.19% |



### High-Pollution Warning Results

Random Forest precision: 83.98%; recall: 80.61%; false alarm rate: 1.86%.



Baseline precision: 82.78%; recall: 81.81%; false alarm rate: 2.06%.



Random Forest produced fewer false alarms and higher precision, while the baseline detected slightly more high-pollution cases.



## Repository Structure

The repository contains the analysis notebook in `notebooks/`, model results and recommendations in `outputs/`, visualizations in `figures/`, project documentation in `README.md`, and dependencies in `requirements.txt`.



## Data provenance and reuse

See [DATA_SOURCES.md](DATA_SOURCES.md) for the dataset dimensions, declared data sources, source documentation and attribution, reuse caveats, and acquisition details that still need confirmation. The original data is not included. Update the notebook input path after obtaining data under the applicable source terms.



## Technologies

Python, Jupyter Notebook, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn and PyArrow.



## Limitations

Predictions represent the next available observation, approximately 18–30 hours later. The chronological test split evaluates future observations for cities represented in training, not completely unseen cities. Geographic coverage and observation frequency vary. AQI classes follow the source dataset classification and may differ from national or international standards. The warning model is a research prototype, not a validated operational public-health alert system.



## How to Run

Install dependencies with `pip install -r requirements.txt`, obtain the original dataset separately, open the notebook in Jupyter, set its input path to the local dataset location, and run the cells in sequence.



## Project Focus

Environmental Data Science, Spatial Analysis, Predictive Modelling and Machine Learning.

