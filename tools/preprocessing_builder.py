"""Tool 13: Data Preprocessing Pipeline Builder - Build robust preprocessing pipelines."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in data preprocessing and pipeline construction.

Preprocessing steps:
- Missing value handling
- Encoding (one-hot, label, target)
- Scaling (standard, minmax, robust)
- Feature transformation
- Outlier handling
- Feature selection

Pipeline best practices:
- Fit on train, transform on test
- Avoid data leakage
- Handle new categories
- Document transformations
- Make reproducible"""

def run():
    console.print("[bold cyan]🔧 Data Preprocessing Pipeline Builder[/bold cyan]")
    console.print("[dim]Build robust preprocessing pipelines[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["build-pipeline", "fix-pipeline", "optimize", "template"],
        default="build-pipeline"
    )
    
    if mode == "build-pipeline":
        console.print("\n[yellow]Describe your data:[/yellow]")
        data_desc = get_multiline_input("Enter description (type 'END' when done):")
        
        problem_type = Prompt.ask("[green]Problem type[/green]",
                                 choices=["classification", "regression", "clustering"],
                                 default="classification")
        
        prompt = f"""Build preprocessing pipeline:

Data: {data_desc}
Problem: {problem_type}

Provide:
1. 📋 PREPROCESSING STEPS
   Order of operations:
   1. Step 1...
   2. Step 2...

2. 🎯 COLUMN STRATEGIES
   | Column Type | Strategy | Transformer |

3. 💻 SKLEARN PIPELINE
   ```python
   from sklearn.pipeline import Pipeline
   from sklearn.compose import ColumnTransformer
   # Complete pipeline code
   ```

4. ⚠️ DATA LEAKAGE PREVENTION
   - What to avoid
   - Safe practices

5. 🔧 HANDLING EDGE CASES
   - New categories
   - Missing at prediction time

6. 💾 SAVING PIPELINE
   ```python
   # Save/load code
   ```"""

    elif mode == "fix-pipeline":
        console.print("\n[yellow]Describe the issue:[/yellow]")
        issue = get_multiline_input("Enter issue (type 'END' when done):")
        
        console.print("\n[dim]Paste your pipeline code:[/dim]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Fix preprocessing pipeline:

Issue: {issue}
Code:
```python
{code}
```

Provide:
1. 🔍 PROBLEM IDENTIFIED
   - What's wrong
   - Why it's happening

2. ✅ FIXED CODE
   ```python
   # Corrected pipeline
   ```

3. 📝 EXPLANATION
   - What changed
   - Why it fixes the issue"""

    elif mode == "optimize":
        console.print("\n[yellow]Paste your current pipeline:[/yellow]")
        pipeline = get_multiline_input("Enter pipeline (type 'END' when done):")
        
        prompt = f"""Optimize preprocessing pipeline:

Current:
```python
{pipeline}
```

Provide:
1. 📊 ANALYSIS
   - Inefficiencies
   - Improvement opportunities

2. ⚡ OPTIMIZED VERSION
   ```python
   # Optimized pipeline
   ```

3. 📈 IMPROVEMENTS
   - What's better
   - Performance gains"""

    else:  # template
        data_types = Prompt.ask("[green]Data types (numeric, categorical, text, mixed)[/green]",
                               default="mixed")
        
        prompt = f"""Create preprocessing template for {data_types} data:

Provide:
1. 📋 COMPLETE TEMPLATE
   ```python
   # Full preprocessing pipeline template
   ```

2. 📝 CUSTOMIZATION GUIDE
   - How to adapt
   - Common modifications

3. ✅ CHECKLIST
   - Pre-processing checklist"""

    console.print("\n[yellow]Building pipeline...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔧 Preprocessing Pipeline", result, "yellow")

if __name__ == "__main__":
    run()
