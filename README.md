# 📊 Ollama Data Science Tools

**15 AI-Powered Tools for Data Scientists**

A collection of local LLM-powered tools built with [Ollama](https://ollama.ai) to assist with data analysis, machine learning, statistics, and experimental design.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Ollama](https://img.shields.io/badge/Ollama-Required-orange.svg)

## 📋 Tools Included

| # | Tool | Description |
|---|------|-------------|
| 1 | **Dataset Quality Assessment** | Evaluate data quality, find missing values, outliers |
| 2 | **Feature Selection Assistant** | Select best features, reduce dimensions |
| 3 | **Visualization Recommender** | Choose the right chart for your data |
| 4 | **ML Model Explainer** | SHAP, LIME, feature importance explanations |
| 5 | **Data Bias Detection** | Identify and mitigate data biases |
| 6 | **Hypothesis Formulation Guide** | Formulate and test hypotheses |
| 7 | **Statistics Method Selector** | Choose appropriate statistical tests |
| 8 | **Data Collection Planner** | Plan sampling and collection strategies |
| 9 | **A/B Testing Advisor** | Design and analyze A/B tests |
| 10 | **Regression Analysis Assistant** | Guide regression modeling |
| 11 | **Dataset Augmentation Strategist** | Balance and expand datasets |
| 12 | **Time Series Analysis Coach** | ARIMA, Prophet, forecasting |
| 13 | **Preprocessing Pipeline Builder** | Build sklearn pipelines |
| 14 | **Classification Model Recommender** | Choose best classifier |
| 15 | **Experiment Design Consultant** | Design rigorous experiments |

## 🚀 Quick Start

### Prerequisites

1. **Install Ollama** (https://ollama.ai)
   ```bash
   curl -fsSL https://ollama.ai/install.sh | sh
   ```

2. **Pull a model**
   ```bash
   ollama pull llama3.2
   ```

3. **Start Ollama**
   ```bash
   ollama serve
   ```

### Installation

```bash
cd ollama-datascience-tools
pip install -r requirements.txt
python main.py
```

## 📖 Tool Details

### 1. Dataset Quality Assessment
- Quality scoring across 6 dimensions
- Missing value pattern detection (MCAR/MAR/MNAR)
- Outlier identification
- Data cleaning recommendations

### 2. Feature Selection Assistant
- Filter, wrapper, and embedded methods
- Dimensionality reduction guidance
- Feature engineering suggestions

### 3. Visualization Recommender
- Chart type recommendations
- Matplotlib/Seaborn/Plotly code
- Dashboard design guidance

### 4. ML Model Explainer
- Global and local interpretability
- SHAP and LIME implementation
- Plain English explanations

### 5. Data Bias Detection
- Bias type identification
- Fairness metrics
- Mitigation strategies

### 6. Hypothesis Formulation Guide
- H₀ and H₁ formulation
- Statistical test selection
- Power analysis

### 7. Statistics Method Selector
- Test selection decision tree
- Assumption checking
- Result interpretation

### 8. Data Collection Planner
- Sampling strategies
- Survey design
- Quality assurance

### 9. A/B Testing Advisor
- Test design
- Sample size calculation
- Results analysis

### 10. Regression Analysis Assistant
- Model selection
- Assumption checking
- Coefficient interpretation

### 11. Dataset Augmentation Strategist
- SMOTE, ADASYN
- Image/text augmentation
- Class balancing

### 12. Time Series Analysis Coach
- Stationarity testing
- ARIMA parameter selection
- Forecasting

### 13. Preprocessing Pipeline Builder
- Sklearn pipeline construction
- Data leakage prevention
- Pipeline optimization

### 14. Classification Model Recommender
- Model comparison
- Hyperparameter tuning
- Performance diagnosis

### 15. Experiment Design Consultant
- RCT, factorial designs
- Validity threat analysis
- Protocol development

## 📁 Project Structure

```
ollama-datascience-tools/
├── main.py                        # Main menu
├── requirements.txt               # Dependencies
├── README.md                      # This file
└── tools/
    ├── __init__.py
    ├── base.py                    # Shared utilities
    ├── quality_assessment.py      # Tool 1
    ├── feature_selection.py       # Tool 2
    ├── viz_recommender.py         # Tool 3
    ├── model_explainer.py         # Tool 4
    ├── bias_detection.py          # Tool 5
    ├── hypothesis_guide.py        # Tool 6
    ├── stats_selector.py          # Tool 7
    ├── collection_planner.py      # Tool 8
    ├── ab_testing.py              # Tool 9
    ├── regression_assistant.py    # Tool 10
    ├── augmentation_strategist.py # Tool 11
    ├── timeseries_coach.py        # Tool 12
    ├── preprocessing_builder.py   # Tool 13
    ├── classification_recommender.py # Tool 14
    └── experiment_design.py       # Tool 15
```

## ⚙️ Configuration

Change the default model in `tools/base.py`:
```python
DEFAULT_MODEL = "llama3.2"
```

## 📝 License

MIT License - Free to use and modify!

---

**Happy Analyzing! 📊**
