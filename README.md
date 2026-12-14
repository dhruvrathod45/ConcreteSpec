<h1 align="center">🏗️ Concrete Compressive Strength Prediction</h1>

<p align="center">
  <em>An end-to-end Machine Learning web application — compare 8 regression algorithms, evaluate metrics side-by-side, and predict concrete strength in real-time.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/scikit--learn-1.3+-F7931E?logo=scikit-learn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="License MIT"/>
</p>

---

## 📌 About

**Concrete Compressive Strength Prediction** is a machine learning application designed to model the complex, non-linear relationship between concrete raw components, curing age, and its final compressive strength ($\text{MPa}$). 

The project evaluates **8 Machine Learning Regression Algorithms** across 5 metrics, identifies **Random Forest Regressor** as the top-performing model ($R^2 = 0.9128$), and serves it via an interactive Streamlit web application for real-time predictions and feature importance visualization.

---

## ✨ Features

| Category | Details |
|----------|---------|
| **Data Processing** | Reads `Concrete_Data.xls` (1,030 samples), automatically identifies & drops duplicate rows |
| **8 Regression Models** | Linear Regression, Ridge, Lasso, ElasticNet, Decision Tree, Random Forest, Gradient Boosting, SVR |
| **5 Metric Evaluation** | Evaluates models using Mean Absolute Error (MAE), Mean Squared Error (MSE), Root Mean Squared Error (RMSE), $R^2$ Score, and Explained Variance Score (EVS) |
| **Best Model Selection** | Automatically selects and serializes the best model (**Random Forest**) to `concrete_model.pkl` |
| **Interactive Web App** | Streamlit UI with input fields for 8 concrete mixture features and instant strength prediction |
| **Feature Importance Plotting** | Visual bar chart breakdown of ingredient impact on compressive strength |
| **Jupyter & Python Support** | Includes both `.py` script and section-by-section `.ipynb` notebook versions |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Framework** | Streamlit 1.30+ |
| **Data Processing** | Pandas, NumPy |
| **Machine Learning** | scikit-learn (Linear Regression, Ridge, Lasso, ElasticNet, Decision Tree, Random Forest, Gradient Boosting, SVR) |
| **Visualization** | Matplotlib, Seaborn |
| **Serialization** | Joblib / Pickle |
| **File Support** | XLS (via xlrd / openpyxl) |

---

## 📊 Model Performance & Comparison Table

All 8 algorithms were evaluated on the test set ($20\%$ test split):

| Model | MAE | MSE | RMSE | R² Score | Explained Variance |
|---|---|---|---|---|---|
| 🏆 **Random Forest Regressor** | **3.4255** | **26.0280** | **5.1018** | **0.9128** | **0.9147** |
| 🥈 **Gradient Boosting Regressor** | 4.0990 | 30.4726 | 5.5202 | 0.8979 | 0.9006 |
| 🥉 **Decision Tree Regressor** | 3.8635 | 40.7287 | 6.3819 | 0.8635 | 0.8635 |
| ElasticNet Regression | 8.8959 | 125.2489 | 11.1915 | 0.5802 | 0.5818 |
| Lasso Regression | 8.8959 | 125.2441 | 11.1912 | 0.5802 | 0.5818 |
| Ridge Regression | 8.8960 | 125.2652 | 11.1922 | 0.5801 | 0.5818 |
| Linear Regression | 8.8960 | 125.2653 | 11.1922 | 0.5801 | 0.5818 |
| Support Vector Regressor (SVR) | 12.3116 | 238.0312 | 15.4283 | 0.2021 | 0.2208 |

---

## 📐 Evaluation Metrics Explained

| Metric | Formula / Concept | Interpretation |
|--------|-------------------|----------------|
| **MAE** | $\frac{1}{n}\sum \|y_i - \hat{y}_i\|$ | Average absolute difference between actual & predicted strength (lower is better) |
| **MSE** | $\frac{1}{n}\sum (y_i - \hat{y}_i)^2$ | Penalizes larger prediction errors (lower is better) |
| **RMSE** | $\sqrt{\text{MSE}}$ | Standard deviation of residuals in original units ($\text{MPa}$) (lower is better) |
| **R² Score** | $1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ | Coefficient of determination — percentage of variance explained ($1.0$ is perfect) |
| **EVS** | $1 - \frac{\text{Var}(y - \hat{y})}{\text{Var}(y)}$ | Explained Variance Score — measures error variability relative to target variance |

---

## 💡 Feature Importances (Random Forest)

| Feature | Description | Importance Weight |
|---|---|---|
| ⏳ **Age** | Curing duration ($1$ to $365$ days) | `36.08%` |
| 🧱 **Cement** | Primary binding material ($\text{kg/m}^3$) | `30.20%` |
| 🧪 **Superplasticizer** | Chemical admixture for workability ($\text{kg/m}^3$) | `9.12%` |
| 💧 **Water** | Water content ($\text{kg/m}^3$) | `8.45%` |
| 🌋 **Blast Furnace Slag** | Supplementary cementitious material ($\text{kg/m}^3$) | `7.21%` |
| 🪨 **Fine Aggregate** | Sand component ($\text{kg/m}^3$) | `4.58%` |
| 🏔️ **Coarse Aggregate** | Gravel / crushed stone component ($\text{kg/m}^3$) | `2.68%` |
| 🌪️ **Fly Ash** | Supplementary material ($\text{kg/m}^3$) | `1.67%` |

---

## 📁 Project Structure

```
github_upload/
├── app.py                    # Main Streamlit web application
├── train_and_compare.py      # Python script to train 8 models & save best model
├── train_and_compare.ipynb   # Jupyter Notebook version with sectioned markdown cells
├── casestudy2.ipynb          # Exploratory Data Analysis & Case Study Notebook
├── Concrete_Data.xls         # Dataset containing concrete mix compositions & strength
├── concrete_model.pkl        # Pre-trained best model (Random Forest, R² = 0.9128)
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
└── .gitignore                # Git ignore configuration
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher

### 1. Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/concrete-strength-prediction.git
cd concrete-strength-prediction

# Create virtual environment (Optional but recommended)
python -m venv venv
source venv/bin/activate    # Linux / Mac
venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Web App

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`.

---

## 🌐 Deployment Guide

### Option 1: Streamlit Community Cloud (Recommended)

1. Push your code to a public GitHub repository.
2. Sign in to **[share.streamlit.io](https://share.streamlit.io)** using your GitHub account.
3. Click **New App**, select your repository, main branch, and set main file path to `app.py`.
4. Click **Deploy**! Your app will be live with a shareable URL.

### Option 2: Docker Container Deployment

Create a `Dockerfile` in the root folder:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build & run container:
```bash
docker build -t concrete-strength-app .
docker run -p 8501:8501 concrete-strength-app
```

---

## 👨‍💻 Author

- **Author**: Musa Kazmi
- **GitHub**: [@Musa-kazmi](https://github.com/Musa-kazmi)
- **LinkedIn**: [Musa Kazmi](https://www.linkedin.com/in/musa-kazmi-6b99973b4)
- **Email**: kazmi6261@gmail.com

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
