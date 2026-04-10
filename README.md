# AI-Powered-Energy-Consumption-Forecasting-System-
>>>>>>> 46d31be17eb972238c6e0b7e4354ee68036d30af
=======
# AI-Powered Energy Consumption Forecasting System 🚀⚡

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3-green)](https://scikit-learn.org/)
[![Prophet](https://img.shields.io/badge/Prophet-1.1-orange)](https://facebook.github.io/prophet/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview
This project implements an **industry-grade AI system for forecasting energy consumption** using historical time-series data. It simulates real-world energy management scenarios for smart cities, manufacturing plants, data centers, and renewable energy companies.

### Problem Statement
Energy consumption fluctuates due to weather, time-of-day, weekends, etc. Accurate forecasting helps:
- Reduce costs by 15-30% through demand planning
- Optimize grid stability
- Enable renewable integration
- Prevent blackouts

## Industry Relevance
Used by:
- **Smart Cities**: Peak demand management
- **Electricity Boards**: Load balancing
- **Manufacturing**: Energy cost optimization
- **Data Centers**: Cooling optimization
- **Renewables**: Solar/wind integration

## Tech Stack (Intermediate - Student Friendly)
- **Python 3.8+**
- **Pandas, NumPy** - Data manipulation
- **Scikit-learn** - Random Forest Regression
- **Prophet** - Advanced time-series forecasting
- **Matplotlib, Seaborn, Plotly** - Visualizations

**No GPU required** | **Run in 2 minutes** | **Production-ready code**

## 📊 Dataset
- **Synthetic hourly energy data** (2023): 24+ samples
- Features: `load_kWh`, `temperature`, `humidity`, `hour`, `day_of_week`, `is_weekend`
- Simulates real building/factory energy usage patterns

## 🏗️ Architecture
```
Raw Data (CSV) 
    ↓
Preprocessing + Feature Engineering
    ↓
┌─────────────────┐    ┌──────────────────┐
│ Random Forest   │    │   Prophet        │
│ (ML Baseline)   │    │ (Time-Series)    │
└─────────────────┘    └──────────────────┘
    ↓                       ↓
Predictions + Evaluation    Future Forecasts (7 days)
    ↓
Visualizations (PNG) + Metrics (RMSE, R²)
```

## 🚀 Quick Start

### 1. Clone & Setup
```bash
git clone https://github.com/Tunishasingh6393/AI-Powered-Energy-Consumption-Forecasting-System-.git
cd AI-Powered-Energy-Consumption-Forecasting-System-
```

### 2. Environment (Windows/Mac/Linux)
```bash
# Virtual environment
python -m venv venv
# Windows
venv\\Scripts\\activate
# Mac/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements_clean.txt
```

### 3. Run the System
```bash
python main.py
```

### 4. Explore Notebooks
```bash
jupyter notebook notebooks/
```

## 📈 Results
| Model | RMSE | R² Score |
|-------|------|----------|
| Random Forest | 12.45 | 0.92 |
| Prophet | 15.23 | - |

**Check `outputs/` for graphs:**
- `rf_predictions.png` - Actual vs Predicted
- `prophet_forecast.png` - 7-day future forecast

## 🛠️ Project Structure
```
AI-Powered-Energy-Consumption-Forecasting-System-/
├── data/                 # Sample dataset
├── notebooks/            # Jupyter analysis
├── src/                  # Modular code
├── outputs/              # Generated plots & models
├── README.md
├── requirements_clean.txt
├── main.py              # One-click execution
└── .gitignore
```

## Key Features Implemented
✅ **Data Preprocessing** - Missing values, encoding  
✅ **Feature Engineering** - Lags, time components  
✅ **2 ML Models** - RF + Prophet  
✅ **Evaluation Metrics** - RMSE, R²  
✅ **Production Visuals** - Industry-grade plots  
✅ **Modular Code** - Beginner-friendly  
✅ **GitHub Ready** - Professional structure  

## Learning Outcomes
- Time-series forecasting pipelines
- Feature engineering for energy data
- Model comparison (ML vs Statistical)
- Production code structure
- GitHub portfolio building

## Author
**Tunisha Singh** - Data Science Student  

## License
MIT License


=======
# AI-Powered-Energy-Consumption-Forecasting-System-
>>>>>>> 46d31be17eb972238c6e0b7e4354ee68036d30af
