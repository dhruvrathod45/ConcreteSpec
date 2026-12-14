# ConcreteSpec

## AI-Based Concrete Strength Prediction

**Developer:** Dhruv Rathod  
**Repository:** [github.com/dhruvrathod45/ConcreteSpec](https://github.com/dhruvrathod45/ConcreteSpec)

ConcreteSpec is a machine-learning application that predicts concrete compressive strength using concrete ingredient quantities and curing age. It provides an accessible interface for exploring material mixtures and analysing likely strength outcomes.

Concrete strength prediction supports materials analysis and preliminary quality assessment. It can help compare mix configurations and understand the relative influence of ingredients while complementing, rather than replacing, laboratory testing and engineering verification.

---

## Key Features

- Predicts concrete compressive strength from eight input variables.
- Compares and evaluates multiple regression algorithms.
- Analyses the concrete mixture dataset.
- Provides an interactive Streamlit prediction interface.
- Displays feature-importance data for a supported tree-based model.

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib
- Seaborn
- xlrd
- openpyxl

## Machine Learning Workflow

1. **Dataset loading**  
   The project loads `Concrete_Data.xls` into a Pandas DataFrame.

2. **Data preprocessing**  
   Duplicate observations are identified and removed, and the input features are separated from the compressive-strength target.

3. **Model training**  
   The notebook trains and compares regression models, including linear, tree-based, ensemble, and support-vector approaches.

4. **Model evaluation**  
   Models are evaluated with regression metrics such as mean absolute error, mean squared error, root mean squared error, R-squared score, and explained variance.

5. **Concrete strength prediction**  
   The selected trained model is saved as `concrete_model.pkl` and loaded by the Streamlit application to generate strength predictions.

## Dataset

The project uses the Concrete Compressive Strength dataset containing concrete mixture components, curing age, and measured compressive strength.

### Input Variables

| Variable | Unit |
|---|---|
| Cement | kg/m³ |
| Blast Furnace Slag | kg/m³ |
| Fly Ash | kg/m³ |
| Water | kg/m³ |
| Superplasticizer | kg/m³ |
| Coarse Aggregate | kg/m³ |
| Fine Aggregate | kg/m³ |
| Age | Days |

### Prediction Target

- Concrete compressive strength in megapascals (MPa)

The dataset is attributed to I-Cheng Yeh and is available from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength).

## Installation and Execution

### Prerequisites

- Python 3.10 or later
- Windows PowerShell

```powershell
git clone https://github.com/dhruvrathod45/ConcreteSpec.git
cd ConcreteSpec
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run app.py
```

After startup, Streamlit provides a local address, typically `http://localhost:8501`.

To work with the model-comparison notebook, open `train_and_compare.ipynb` in VS Code or Jupyter and run it with the project virtual environment as the selected kernel.

## Project Structure

```text
ConcreteSpec/
├── app.py                  # Streamlit prediction interface
├── train_and_compare.ipynb # Dataset analysis and model comparison
├── Concrete_Data.xls       # Concrete mixture dataset
├── concrete_model.pkl      # Trained model used by the application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── .gitignore              # Ignored local and generated files
```

## Screenshots

### Application Dashboard

```text
![ConcreteSpec application dashboard](screenshots/application-dashboard.png)
```

### Concrete Strength Prediction

```text
![ConcreteSpec strength prediction](screenshots/concrete-strength-prediction.png)
```

### Model Performance

```text
![ConcreteSpec model performance](screenshots/model-performance.png)
```

Screenshot placeholders are provided for future project images. They do not currently link to stored screenshots.

## Developer

**Dhruv Rathod**  
B.Tech Computer Science and Engineering — Artificial Intelligence & Machine Learning

GitHub: [https://github.com/dhruvrathod45](https://github.com/dhruvrathod45)


