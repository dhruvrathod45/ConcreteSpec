# ConcreteX

## AI-Based Concrete Strength Prediction System

**Developer: Dhruv Rathod**

ConcreteX is a machine-learning portfolio project for estimating the compressive strength of concrete mixtures. It uses ingredient quantities and curing age to support concrete quality analysis and materials research.

---

## About the Project

Concrete compressive strength depends on cement, supplementary materials, water, aggregates, chemical admixtures, and curing age. ConcreteX applies regression models to learn relationships between these inputs and the measured strength in megapascals (MPa).

The project includes model training and comparison, an interactive Streamlit application, and feature-importance visualization for the trained Random Forest model.

## Problem Statement

Concrete strength testing is important, but laboratory testing requires time and resources. A data-driven estimate can help researchers and construction professionals compare likely mix outcomes, identify influential ingredients, and support informed quality-analysis workflows. Predictions are estimates and do not replace required laboratory testing or engineering certification.

## Features

- Concrete compressive-strength prediction from mixture inputs and curing age.
- Comparison of eight machine-learning regression algorithms.
- Model evaluation using MAE, MSE, RMSE, R², and explained variance.
- Concrete dataset loading and exploratory analysis.
- Interactive Streamlit application.
- Feature-importance visualization for supported tree-based models.

## Technology Stack

| Category | Technology |
|---|---|
| Language | Python |
| Data processing | Pandas, NumPy |
| Machine learning | Scikit-learn |
| Interactive application | Streamlit |
| Visualization | Matplotlib, Seaborn |
| Model serialization | Joblib |
| Dataset format | XLS through xlrd/openpyxl |

## Machine Learning Workflow

1. **Dataset loading:** Read `Concrete_Data.xls` with Pandas.
2. **Data preprocessing:** Inspect and remove duplicate observations.
3. **Exploratory data analysis:** Review distributions, correlations, and relationships in the notebook.
4. **Model training:** Train eight regression algorithms on the prepared data.
5. **Model comparison:** Compare performance on a held-out test set.
6. **Model evaluation:** Use MAE, MSE, RMSE, R², and explained variance.
7. **Strength prediction:** Serve the selected trained model through `app.py`.

## Dataset

The project uses the **Concrete Compressive Strength** dataset. The dataset contains 1,030 observations and 9 fields:

| Field | Unit | Description |
|---|---|---|
| Cement | kg/m³ | Portland cement quantity |
| Blast Furnace Slag | kg/m³ | Ground granulated blast-furnace slag |
| Fly Ash | kg/m³ | Fly ash quantity |
| Water | kg/m³ | Water quantity |
| Superplasticizer | kg/m³ | Chemical admixture quantity |
| Coarse Aggregate | kg/m³ | Coarse aggregate quantity |
| Fine Aggregate | kg/m³ | Fine aggregate quantity |
| Age | days | Curing age |
| Concrete Compressive Strength | MPa | Target compressive strength |

The dataset is attributed to I-Cheng Yeh and is available in the UCI Machine Learning Repository: [Concrete Compressive Strength](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength).

## Installation and Execution

### Requirements

- Python 3.10 or later
- Windows PowerShell

From the project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Run the Application

```powershell
streamlit run app.py
```

Open the local URL displayed by Streamlit, typically `http://localhost:8501`.

### Run the Training Notebook

Open `train_and_compare.ipynb` in VS Code or Jupyter and run the cells from a Jupyter kernel started in the project environment.

```powershell
python -m pip install jupyter
python -m jupyter notebook
```

## Project Structure

```text
ConcreteSpec/
├── app.py                  # Streamlit prediction application
├── train_and_compare.ipynb # Dataset analysis and model-comparison notebook
├── Concrete_Data.xls       # Concrete mixture dataset
├── concrete_model.pkl      # Preserved trained model used by the application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── LICENSE                 # Original MIT license notice
└── .gitignore              # Ignored local and generated files
```

## Screenshots

Screenshots can be added here after the application is deployed or launched locally:

```text
![ConcreteX Application](screenshots/concretex-home.png)
![ConcreteX Prediction Result](screenshots/concretex-prediction.png)
![ConcreteX Feature Importance](screenshots/concretex-feature-importance.png)
```

## Author

**Dhruv Rathod**

GitHub: [https://github.com/dhruvrathod45](https://github.com/dhruvrathod45)
