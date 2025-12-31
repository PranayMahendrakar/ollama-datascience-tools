"""Tool 14: Classification Model Recommender - Choose the best classification model."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in machine learning classification models.

Models:
- Logistic Regression
- Decision Trees
- Random Forest
- Gradient Boosting (XGBoost, LightGBM, CatBoost)
- SVM
- KNN
- Naive Bayes
- Neural Networks

Selection factors:
- Data size
- Feature types
- Interpretability needs
- Training time
- Prediction speed
- Class imbalance"""

def run():
    console.print("[bold cyan]🎯 Classification Model Recommender[/bold cyan]")
    console.print("[dim]Choose the best classification model[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["recommend", "compare", "tune", "diagnose"],
        default="recommend"
    )
    
    if mode == "recommend":
        console.print("\n[yellow]Describe your classification problem:[/yellow]")
        problem = get_multiline_input("Enter description (type 'END' when done):")
        
        num_classes = Prompt.ask("[green]Number of classes[/green]", default="2")
        data_size = Prompt.ask("[green]Dataset size[/green]", choices=["small", "medium", "large"], default="medium")
        priority = Prompt.ask("[green]Priority[/green]", 
                             choices=["accuracy", "interpretability", "speed", "balanced"],
                             default="accuracy")
        
        prompt = f"""Recommend classification model:

Problem: {problem}
Classes: {num_classes}
Data size: {data_size}
Priority: {priority}

Provide:
1. 🎯 TOP RECOMMENDATION
   - Model
   - Why it's best

2. 📊 MODEL COMPARISON
   | Model | Accuracy | Speed | Interpretability | Best When |

3. 🏆 TOP 3 MODELS
   For each:
   - Strengths
   - Hyperparameters to tune

4. 💻 IMPLEMENTATION
   ```python
   from sklearn... 
   # Model code
   ```

5. 📈 EVALUATION
   - Metrics to use
   - Cross-validation

6. ⚠️ CONSIDERATIONS
   - Class imbalance handling
   - Feature importance"""

    elif mode == "compare":
        models = Prompt.ask("[green]Models to compare (comma-separated)[/green]",
                           default="Random Forest, XGBoost, Logistic Regression")
        
        prompt = f"""Compare classification models: {models}

Provide:
1. 📊 DETAILED COMPARISON
   | Aspect | {' | '.join(m.strip() for m in models.split(','))} |
   - Accuracy potential
   - Training speed
   - Prediction speed
   - Memory usage
   - Interpretability
   - Handling missing values
   - Handling categorical features

2. 🎯 BEST USE CASES
   For each model

3. 💻 CODE COMPARISON
   Same problem with each model

4. 🏆 VERDICT
   - Overall recommendation"""

    elif mode == "tune":
        model = Prompt.ask("[green]Which model to tune?[/green]")
        
        prompt = f"""Hyperparameter tuning guide for: {model}

Provide:
1. 🔧 KEY HYPERPARAMETERS
   | Parameter | Range | Default | Impact |

2. 📋 TUNING STRATEGY
   - Order of tuning
   - Most important parameters

3. 💻 TUNING CODE
   ```python
   from sklearn.model_selection import GridSearchCV
   # Hyperparameter tuning code
   ```

4. ⚡ QUICK WINS
   - High-impact, low-effort tuning

5. 📈 EXPECTED IMPROVEMENT
   - Typical gains from tuning"""

    else:  # diagnose
        console.print("\n[yellow]Describe your model issues:[/yellow]")
        issues = get_multiline_input("Enter issues (type 'END' when done):")
        
        prompt = f"""Diagnose classification model:

Issues: {issues}

Provide:
1. 🔍 DIAGNOSIS
   - Likely causes
   - How to verify

2. 🔧 SOLUTIONS
   For each issue:
   - Fix approach
   - Code example

3. 📊 EVALUATION
   - Metrics to check
   - Confusion matrix analysis

4. 💡 IMPROVEMENTS
   - Model changes
   - Feature engineering"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎯 Classification Recommender", result, "magenta")

if __name__ == "__main__":
    run()
