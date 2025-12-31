"""Tool 12: Time Series Analysis Coach - Guide time series modeling."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in time series analysis and forecasting.

Methods:
- Classical: ARIMA, SARIMA, Exponential Smoothing
- Machine Learning: Random Forest, XGBoost
- Deep Learning: LSTM, Prophet, Transformer
- Decomposition: STL, seasonal decomposition

Concepts:
- Stationarity
- Autocorrelation (ACF, PACF)
- Seasonality
- Trend
- Forecasting horizons
- Cross-validation for time series"""

def run():
    console.print("[bold cyan]📅 Time Series Analysis Coach[/bold cyan]")
    console.print("[dim]Guide your time series modeling[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["analyze-series", "select-model", "forecast", "diagnose"],
        default="analyze-series"
    )
    
    if mode == "analyze-series":
        console.print("\n[yellow]Describe your time series:[/yellow]")
        ts_desc = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Analyze time series:

{ts_desc}

Provide:
1. 📊 ANALYSIS STEPS
   - Visual inspection
   - Statistical tests

2. 🔍 CHECK FOR
   - Trend
   - Seasonality
   - Stationarity (ADF test)
   - Outliers

3. 📈 ACF/PACF INTERPRETATION
   - What to look for
   - Model hints

4. 💻 CODE
   ```python
   import statsmodels.api as sm
   # Time series analysis code
   ```

5. 🎯 INITIAL MODEL SUGGESTIONS
   - Based on characteristics"""

    elif mode == "select-model":
        characteristics = Prompt.ask("[green]Series characteristics (trend, seasonal, etc.)[/green]")
        forecast_horizon = Prompt.ask("[green]Forecast horizon[/green]", default="short-term")
        
        prompt = f"""Select time series model:

Characteristics: {characteristics}
Horizon: {forecast_horizon}

Provide:
1. 🎯 RECOMMENDED MODEL
   - Model type
   - Why this choice

2. 🔄 ALTERNATIVES
   | Model | Pros | Cons | Best When |

3. 📋 MODEL PARAMETERS
   - Key parameters
   - How to determine (p, d, q)

4. 💻 IMPLEMENTATION
   ```python
   # Model implementation
   ```

5. ✅ VALIDATION
   - Time series cross-validation"""

    elif mode == "forecast":
        console.print("\n[yellow]Describe your forecasting need:[/yellow]")
        need = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Create forecasting solution:

{need}

Provide:
1. 📈 FORECASTING APPROACH
   - Recommended method
   - Point vs interval forecasts

2. 💻 IMPLEMENTATION
   ```python
   # Forecasting code
   ```

3. 📊 UNCERTAINTY
   - Confidence intervals
   - Prediction intervals

4. ✅ EVALUATION
   - Metrics (MAE, RMSE, MAPE)
   - Backtesting

5. 🔧 UPDATING
   - Re-training strategy"""

    else:  # diagnose
        console.print("\n[yellow]Describe your model issues:[/yellow]")
        issues = get_multiline_input("Enter issues (type 'END' when done):")
        
        prompt = f"""Diagnose time series model:

Issues: {issues}

Provide:
1. 🔍 RESIDUAL ANALYSIS
   - What to check
   - Diagnostic plots

2. ⚠️ COMMON PROBLEMS
   - Autocorrelated residuals
   - Non-stationarity
   - Structural breaks

3. 🔧 SOLUTIONS
   - Model adjustments
   - Transformations

4. 💻 DIAGNOSTIC CODE
   ```python
   # Diagnostic code
   ```"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📅 Time Series Coach", result, "cyan")

if __name__ == "__main__":
    run()
