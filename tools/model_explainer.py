"""Tool 4: Machine Learning Model Explainer - Understand and explain ML models."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in ML interpretability and explainability.

Explainability methods:
- Global: Feature importance, partial dependence, SHAP summary
- Local: LIME, SHAP values, counterfactuals
- Model-specific: Tree visualization, coefficient interpretation

Concepts:
- Feature importance vs feature effect
- Interaction effects
- Prediction explanations
- Model confidence/uncertainty"""

def run():
    console.print("[bold cyan]🔍 Machine Learning Model Explainer[/bold cyan]")
    console.print("[dim]Understand and explain your ML models[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["explain-model", "interpret-prediction", "compare-methods", "report"],
        default="explain-model"
    )
    
    model_type = Prompt.ask("[green]Model type[/green]",
                           choices=["tree-based", "linear", "neural-network", "ensemble", "other"],
                           default="tree-based")
    
    if mode == "explain-model":
        console.print("\n[yellow]Describe your model and problem:[/yellow]")
        model_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Explain this ML model:

Model type: {model_type}
Info: {model_info}

Provide:
1. 🎯 GLOBAL EXPLANATION
   - How the model works overall
   - Key decision factors

2. 📊 FEATURE IMPORTANCE
   - Interpretation of importance
   - Comparison methods (permutation, SHAP, etc.)

3. 📈 FEATURE EFFECTS
   - Partial dependence
   - How features affect predictions

4. 🔗 INTERACTIONS
   - Important feature interactions

5. 💻 CODE
   ```python
   import shap
   # Model explanation code
   ```

6. 📝 NON-TECHNICAL SUMMARY
   - Plain English explanation
   - For stakeholders

7. ⚠️ LIMITATIONS
   - What explanations don't tell us"""

    elif mode == "interpret-prediction":
        console.print("\n[yellow]Describe the prediction to explain:[/yellow]")
        prediction_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Explain this prediction:

Model: {model_type}
Prediction: {prediction_info}

Provide:
1. 🎯 PREDICTION BREAKDOWN
   - Main factors for this prediction
   - Feature contributions

2. 📊 LOCAL EXPLANATION
   - SHAP/LIME values
   - Visualization approach

3. 🔄 COUNTERFACTUALS
   - What would change the prediction
   - Nearest different class

4. 📈 CONFIDENCE
   - Prediction confidence
   - Uncertainty factors

5. 💻 CODE
   ```python
   # Local explanation code
   ```

6. 📝 EXPLANATION TEMPLATE
   "This prediction is [X] because..."
"""

    elif mode == "compare-methods":
        prompt = f"""Compare explainability methods for {model_type}:

1. 📊 METHOD COMPARISON
   | Method | Type | Best For | Limitations |
   - SHAP
   - LIME
   - Permutation Importance
   - Partial Dependence
   - Model-specific methods

2. 🎯 RECOMMENDATIONS
   - When to use each
   - Combinations

3. 💻 IMPLEMENTATION
   ```python
   # Code for each method
   ```

4. ⚠️ PITFALLS
   - Common misinterpretations
   - When not to use"""

    else:  # report
        console.print("\n[yellow]Describe model for explainability report:[/yellow]")
        model_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Generate model explainability report:

Model: {model_type}
Info: {model_info}

Create formal report:

1. 📋 EXECUTIVE SUMMARY
   - Model overview
   - Key insights

2. 📊 GLOBAL INTERPRETABILITY
   - Feature importance
   - Overall behavior

3. 🔍 LOCAL INTERPRETABILITY
   - Example explanations
   - Edge cases

4. ⚠️ FAIRNESS CONSIDERATIONS
   - Potential biases
   - Sensitive features

5. 📝 RECOMMENDATIONS
   - Model improvements
   - Deployment considerations"""

    console.print("\n[yellow]Generating explanation...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔍 Model Explanation", result, "cyan")

if __name__ == "__main__":
    run()
