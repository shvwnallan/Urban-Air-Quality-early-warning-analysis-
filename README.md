# Urban Air Quality Early Warning Analysis

## Project Overview
This project analyses urban air pollution and weather conditions across cities worldwide. It identifies pollution patterns, assesses exposure risks, and develops a machine-learning-based early warning system.

## Project Objectives
- Analyse urban air pollution across cities and countries.
- Examine pollutant concentrations and weather relationships.
- Investigate temporal and geographical pollution patterns.
- Assess data quality, missingness, and spatial coverage bias.
- Predict future AQI categories using machine learning.
- Identify cities with elevated pollution risks.
- Generate stakeholder recommendations.

## Dataset
Source: OpenWeather weather and air pollution dataset.

- 128,323 original observations.
- 599 cities.
- 209 countries.
- 5 continents.
- Period: 24 April 2026 to 29 November 2026.

Pollutants: PM2.5, PM10, NO2, O3, SO2, CO and NH3.

Weather variables include temperature, humidity, pressure, wind speed and wind direction.

The original dataset is not included because of its size. Obtain it separately before reproducing the analysis.

## Methodology
1. Data ingestion and preprocessing.
2. Data quality and missingness assessment.
3. Spatial coverage and location bias analysis.
4. Temporal and geographical pollution analysis.
5. Pollutant distribution and weather relationship analysis.
6. City pollution hotspot identification.
7. Future AQI prediction.
8. Model evaluation.
9. High-pollution warning assessment.
10. Stakeholder recommendations.

## Machine Learning Results

| Metric | Baseline | Random Forest |
|---|---:|---:|
| Accuracy | 71.99% | 72.20% |
| Macro Precision | 64.22% | 64.30% |
| Macro Recall | 63.97% | 64.21% |
| Macro F1 | 64.09% | 64.19% |

### High-Pollution Warning Results

Random Forest:
- Precision: 83.98%
- Recall: 80.61%
- False alarm rate: 1.86%

Baseline:
- Precision: 82.78%
- Recall: 81.81%
- False alarm rate: 2.06%

Random Forest produced fewer false alarms and higher precision, while the baseline detected slightly more high-pollution cases.

## Repository Structure

- `notebooks/` - Complete analysis notebook.
- `outputs/` - Model results, warning predictions, rankings, audits and recommendations.
- `figures/` - Analysis and model evaluation visualizations.
- `README.md` - Project documentation.
- `requirements.txt` - Python dependencies.

## Technologies
Python, Jupyter Notebook, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn and PyArrow.

## Limitations
- Predictions represent the next available observation, approximately 18–30 hours later.
- The chronological test split evaluates future observations for cities represented in training, not completely unseen cities.
- Geographic coverage and observation frequency vary.
- AQI classes follow the source dataset classification and may differ from national or international standards.
- The warning model is a research prototype, not a validated operational public-health alert system.

## How to Run
1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Obtain the original dataset separately.
4. Open the notebook in Jupyter.
5. Update the dataset path if necessary.
6. Run the notebook cells in sequence.

## Project Focus
Environmental Data Science, Spatial Analysis, Predictive Modelling and Machine Learning.
