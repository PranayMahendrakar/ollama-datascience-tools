"""Tool 10: Regression Analysis Assistant - Guide regression modeling."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in regression analysis and predictive modeling.

Regression types:
- Linear (simple, multiple)
- Polynomial
- Logistic (binary, multinomial)
- Ordinal
- Poisson/Negative binomial
- Ridge/Lasso/Elastic Net

Key concepts:
- Assumptions testing
- Multicollinearity (VIF)
- Residual analysis
- Model selection (AIC, BIC)
- Interpretation of coefficients
- Prediction vs inference"""

def run():
    console.print("[bold cyan]📈 Regression Analysis Assistant[/bold cyan]")
    console.print("[dim]Guide your regression modeling[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["select-model", "check-assumptions", "interpret", "improve-model"],
        default="select-model"
    )
    
    if mode == "select-model":
        console.print("\n[yellow]Describe your data and goal:[/yellow]")
        data_info = get_multiline_input("Enter info (type 'END' when done):")
        
        outcome_type = Prompt.ask("[green]Outcome variable type[/green]",
                                 choices=["continuous", "binary", "count", "ordinal", "time-to-event"],
                                 default="continuous")
        
        prompt = f"""Select regression model:

Outcome: {outcome_type}
Data: {data_info}

Provide:
1. 🎯 RECOMMENDED MODEL
   - Model type
   - Why this choice

2. 🔄 ALTERNATIVES
   - Other options
   - Trade-offs

3. ✅ ASSUMPTIONS
   - What to check
   - How to test

4. 💻 IMPLEMENTATION
   ```python
   import statsmodels.api as sm
   # Regression code
   ```

5. 📊 MODEL COMPARISON
   - How to compare models"""

    elif mode == "check-assumptions":
        model_type = Prompt.ask("[green]Model type[/green]", default="linear regression")
        
        console.print("\n[dim]Paste model output (optional):[/dim]")
        output = get_multiline_input("Enter output (or 'END' to skip):")
        
        prompt = f"""Check assumptions for: {model_type}

{"Output:" + chr(10) + output if output.strip() else ""}

Provide:
1. 📋 ASSUMPTION CHECKLIST
   For each assumption:
   - What to check
   - How to test
   - What's acceptable

2. 💻 DIAGNOSTIC CODE
   ```python
   # Assumption checking code
   ```

3. 📊 VISUAL DIAGNOSTICS
   - Plots to create
   - What to look for

4. 🔧 IF VIOLATED
   - Transformations
   - Robust alternatives"""

    elif mode == "interpret":
        console.print("\n[yellow]Paste regression output:[/yellow]")
        output = get_multiline_input("Enter output (type 'END' when done):")
        
        prompt = f"""Interpret regression results:

{output}

Provide:
1. 📊 COEFFICIENT INTERPRETATION
   For each coefficient:
   - Meaning
   - Effect size
   - Significance

2. 🎯 MODEL FIT
   - R² interpretation
   - Overall significance

3. 📈 PRACTICAL SIGNIFICANCE
   - Real-world meaning
   - Effect magnitude

4. ⚠️ CAVEATS
   - Limitations
   - What NOT to conclude

5. 📝 REPORT FORMAT
   - How to write up"""

    else:  # improve-model
        console.print("\n[yellow]Describe current model issues:[/yellow]")
        issues = get_multiline_input("Enter issues (type 'END' when done):")
        
        prompt = f"""Improve regression model:

Issues: {issues}

Provide:
1. 🔍 DIAGNOSIS
   - What's wrong
   - Root cause

2. 🔧 SOLUTIONS
   - Feature engineering
   - Transformations
   - Regularization

3. 💻 IMPROVED MODEL
   ```python
   # Improved regression code
   ```

4. 📊 VALIDATION
   - How to verify improvement"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📈 Regression Analysis", result, "blue")

if __name__ == "__main__":
    run()
