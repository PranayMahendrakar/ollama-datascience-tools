"""Tool 7: Statistics Method Selector - Choose the right statistical method."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert statistician helping select appropriate methods.

Categories:
- Descriptive statistics
- Inferential statistics
- Parametric vs non-parametric
- Bayesian vs frequentist

Tests by scenario:
- Comparing means: t-test, ANOVA, Mann-Whitney
- Comparing proportions: Chi-square, Fisher's exact
- Correlation: Pearson, Spearman, Kendall
- Regression: Linear, logistic, ordinal

Always consider assumptions and sample size."""

def run():
    console.print("[bold cyan]📊 Statistics Method Selector[/bold cyan]")
    console.print("[dim]Choose the right statistical method[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["select-test", "check-assumptions", "interpret-results", "learn-method"],
        default="select-test"
    )
    
    if mode == "select-test":
        goal = Prompt.ask(
            "[green]What's your goal?[/green]",
            choices=["compare-groups", "find-relationship", "predict", "describe", "other"],
            default="compare-groups"
        )
        
        console.print("\n[yellow]Describe your data:[/yellow]")
        data_desc = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Select statistical method:

Goal: {goal}
Data: {data_desc}

Provide:
1. 🎯 RECOMMENDED METHOD
   - Test/method name
   - Why it's appropriate

2. 📋 DECISION TREE
   ```
   Question 1 → Yes/No → ...
   ```

3. ✅ ASSUMPTIONS
   - List all assumptions
   - How to check each

4. 🔄 ALTERNATIVES
   - If assumptions fail
   - Other valid approaches

5. 💻 CODE
   ```python
   # Implementation code
   ```

6. 📊 RESULT INTERPRETATION
   - What to look for
   - How to report"""

    elif mode == "check-assumptions":
        test = Prompt.ask("[green]Which test/method?[/green]")
        
        console.print("\n[dim]Paste your data summary (optional):[/dim]")
        data = get_multiline_input("Enter data (or 'END' to skip):")
        
        prompt = f"""Check assumptions for: {test}

{"Data: " + data if data.strip() else ""}

Provide:
1. 📋 ASSUMPTIONS LIST
   For each assumption:
   - What it is
   - Why it matters
   - How to test it

2. 💻 DIAGNOSTIC CODE
   ```python
   # Assumption checking code
   ```

3. 📊 INTERPRETATION
   - What results mean
   - Thresholds

4. 🔧 IF VIOLATED
   - Transformations
   - Alternative tests"""

    elif mode == "interpret-results":
        console.print("\n[yellow]Paste your statistical output:[/yellow]")
        output = get_multiline_input("Enter output (type 'END' when done):")
        
        prompt = f"""Interpret these results:

{output}

Provide:
1. 📊 PLAIN ENGLISH
   - What results mean

2. 🎯 KEY METRICS
   - Important values
   - Effect sizes

3. 📈 STATISTICAL SIGNIFICANCE
   - P-value interpretation
   - Confidence intervals

4. ⚠️ CAVEATS
   - Limitations
   - Common misinterpretations

5. 📝 REPORT FORMAT
   - APA-style reporting"""

    else:  # learn-method
        method = Prompt.ask("[green]Which method to learn?[/green]")
        
        prompt = f"""Explain: {method}

1. 📚 OVERVIEW
   - What it is
   - When to use

2. 🔢 MATHEMATICS
   - Formula
   - Intuition

3. ✅ ASSUMPTIONS
   - Requirements

4. 💻 IMPLEMENTATION
   ```python
   # Code example
   ```

5. 📊 INTERPRETATION
   - Output meaning
   - Reporting

6. 📚 RESOURCES
   - Further reading"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📊 Statistics Selector", result, "green")

if __name__ == "__main__":
    run()
