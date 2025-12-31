"""Tool 2: Feature Selection Assistant - Select the best features for your model."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in feature engineering and selection.

Feature selection methods:
- Filter methods (correlation, chi-square, mutual information)
- Wrapper methods (RFE, forward/backward selection)
- Embedded methods (L1/L2 regularization, tree importance)
- Dimensionality reduction (PCA, LDA)

Consider:
- Multicollinearity
- Feature importance
- Domain knowledge
- Computational cost
- Interpretability needs"""

def run():
    console.print("[bold cyan]🎯 Feature Selection Assistant[/bold cyan]")
    console.print("[dim]Select the best features for your model[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["recommend-method", "analyze-features", "reduce-dimensions", "engineer-features"],
        default="recommend-method"
    )
    
    problem_type = Prompt.ask("[green]Problem type[/green]",
                             choices=["classification", "regression", "clustering", "other"],
                             default="classification")
    
    if mode == "recommend-method":
        num_features = Prompt.ask("[green]Number of features[/green]", default="50")
        num_samples = Prompt.ask("[green]Number of samples[/green]", default="1000")
        
        console.print("\n[dim]Describe your features (optional):[/dim]")
        features_info = get_multiline_input("Enter feature info (or 'END' to skip):")
        
        prompt = f"""Recommend feature selection methods:

Problem: {problem_type}
Features: {num_features}
Samples: {num_samples}
{"Feature info: " + features_info if features_info.strip() else ""}

Provide:
1. 🎯 RECOMMENDED APPROACH
   - Best method for your case
   - Why this method

2. 📊 METHOD COMPARISON
   | Method | Pros | Cons | Best For |
   - Filter methods
   - Wrapper methods
   - Embedded methods

3. 🔄 PIPELINE
   Step-by-step process:
   1. Initial filtering
   2. Main selection
   3. Validation

4. 💻 IMPLEMENTATION
   ```python
   # Feature selection code
   from sklearn.feature_selection import ...
   ```

5. ⚠️ PITFALLS
   - Common mistakes
   - Data leakage risks

6. ✅ VALIDATION
   - How to verify selection"""

    elif mode == "analyze-features":
        console.print("\n[yellow]Describe your features:[/yellow]")
        features = get_multiline_input("Enter feature descriptions (type 'END' when done):")
        
        prompt = f"""Analyze these features:

Problem: {problem_type}
Features:
{features}

Provide:
1. 📊 FEATURE ANALYSIS
   For each feature:
   - Type (numerical/categorical)
   - Importance estimate
   - Potential issues

2. 🔗 CORRELATION ANALYSIS
   - Likely correlations
   - Multicollinearity risks

3. 🎯 SELECTION RECOMMENDATIONS
   - Must-keep features
   - Candidates for removal
   - Features to combine

4. 🔧 TRANSFORMATION SUGGESTIONS
   - Encoding needs
   - Scaling recommendations
   - Interaction features

5. 💻 ANALYSIS CODE
   ```python
   # Feature analysis code
   ```"""

    elif mode == "reduce-dimensions":
        console.print("\n[yellow]Describe your high-dimensional data:[/yellow]")
        data_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Recommend dimensionality reduction:

Problem: {problem_type}
Data:
{data_info}

Provide:
1. 🎯 RECOMMENDED TECHNIQUE
   - PCA vs LDA vs UMAP vs t-SNE
   - Why this choice

2. 📊 TECHNIQUE COMPARISON
   | Technique | Use Case | Preserves |

3. 🔢 COMPONENT SELECTION
   - How many to keep
   - Variance explained

4. 💻 IMPLEMENTATION
   ```python
   # Dimensionality reduction code
   ```

5. 📈 VISUALIZATION
   - How to visualize results"""

    else:  # engineer-features
        console.print("\n[yellow]Describe your data and problem:[/yellow]")
        problem_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Suggest feature engineering:

Problem: {problem_type}
Context:
{problem_info}

Provide:
1. 🔧 FEATURE IDEAS
   - New features to create
   - Domain-specific features

2. 🔄 TRANSFORMATIONS
   - Mathematical transforms
   - Aggregations
   - Interactions

3. 📅 TIME FEATURES (if applicable)
   - Lag features
   - Rolling statistics

4. 📝 TEXT FEATURES (if applicable)
   - NLP features

5. 💻 IMPLEMENTATION
   ```python
   # Feature engineering code
   ```"""

    console.print("\n[yellow]Analyzing features...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎯 Feature Selection", result, "green")

if __name__ == "__main__":
    run()
