# Installation Guide - Windows/Mac/Linux

## Prerequisites
- Python 3.8+
- Git

## Step-by-Step Setup

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/AI-Energy-Forecasting.git
cd AI-Energy-Forecasting
```

### 2. Virtual Environment (Recommended)
**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Verify Installation
```bash
python -c "import pandas, sklearn, prophet; print('All good!')"
```

### 5. Run Project
```bash
python main.py
```

## Troubleshooting
- **Prophet install fails**: `pip install pystan==3.8.0 --upgrade && pip install prophet`
- **Windows Prophet**: Use `conda install -c conda-forge prophet`
- **Jupyter**: `pip install jupyterlab`

## Project Structure After Run
```
outputs/
├── rf_predictions.png
├── prophet_forecast.png
└── eda_plots.png (from notebooks)
models/
├── rf_model.pkl
└── prophet_model.json
```

**Expected runtime: ~30 seconds | Outputs: Professional graphs + metrics**

