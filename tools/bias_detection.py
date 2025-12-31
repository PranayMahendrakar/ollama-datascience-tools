"""Tool 5: Data Bias Detection System - Identify and mitigate data biases."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in data ethics, fairness, and bias detection.

Bias types:
- Selection bias
- Measurement bias
- Confirmation bias
- Historical bias
- Representation bias
- Aggregation bias
- Evaluation bias

Fairness metrics:
- Demographic parity
- Equalized odds
- Calibration
- Individual fairness

Mitigation strategies:
- Pre-processing (resampling, reweighting)
- In-processing (fairness constraints)
- Post-processing (threshold adjustment)"""

def run():
    console.print("[bold cyan]⚖️ Data Bias Detection System[/bold cyan]")
    console.print("[dim]Identify and mitigate biases in your data[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["detect-bias", "fairness-audit", "mitigation-plan", "bias-types"],
        default="detect-bias"
    )
    
    if mode == "detect-bias":
        console.print("\n[yellow]Describe your dataset and use case:[/yellow]")
        data_info = get_multiline_input("Enter info (type 'END' when done):")
        
        sensitive_attrs = Prompt.ask("[green]Sensitive attributes (comma-separated)[/green]",
                                    default="gender, race, age")
        
        prompt = f"""Detect biases in this data:

Data: {data_info}
Sensitive attributes: {sensitive_attrs}

Provide:
1. 🔍 BIAS ASSESSMENT
   For each sensitive attribute:
   - Representation analysis
   - Distribution comparison
   - Potential bias indicators

2. ⚠️ BIAS TYPES FOUND
   | Bias Type | Evidence | Severity | Impact |

3. 📊 STATISTICAL TESTS
   - Group comparisons
   - Disparity metrics

4. 🎯 HIGH-RISK AREAS
   - Most concerning biases
   - Downstream effects

5. 💻 DETECTION CODE
   ```python
   # Bias detection code
   ```

6. 📝 REPORT SUMMARY
   - Key findings
   - Recommendations"""

    elif mode == "fairness-audit":
        console.print("\n[yellow]Describe your ML model and predictions:[/yellow]")
        model_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Conduct fairness audit:

Model info:
{model_info}

Provide:
1. 📊 FAIRNESS METRICS
   | Metric | Definition | Value by Group |
   - Demographic parity
   - Equalized odds
   - Predictive parity

2. 🔍 DISPARITY ANALYSIS
   - Group comparisons
   - Statistical significance

3. ⚠️ FAIRNESS VIOLATIONS
   - Which metrics fail
   - Magnitude of unfairness

4. 💻 AUDIT CODE
   ```python
   from fairlearn.metrics import ...
   # Fairness audit code
   ```

5. 📝 COMPLIANCE
   - Regulatory considerations
   - Documentation needs"""

    elif mode == "mitigation-plan":
        bias_type = Prompt.ask("[green]What bias to mitigate?[/green]")
        
        console.print("\n[dim]Describe the context:[/dim]")
        context = get_multiline_input("Enter context (type 'END' when done):")
        
        prompt = f"""Create bias mitigation plan:

Bias: {bias_type}
Context: {context}

Provide:
1. 🎯 MITIGATION STRATEGIES
   Pre-processing:
   - Techniques
   - Pros/cons
   
   In-processing:
   - Techniques
   - Pros/cons
   
   Post-processing:
   - Techniques
   - Pros/cons

2. 📋 RECOMMENDED APPROACH
   - Best strategy for this case
   - Implementation steps

3. 💻 IMPLEMENTATION
   ```python
   # Bias mitigation code
   ```

4. 📊 EVALUATION
   - How to measure success
   - Trade-offs to monitor

5. ⚠️ LIMITATIONS
   - What can't be fixed
   - Ongoing monitoring needs"""

    else:  # bias-types
        domain = Prompt.ask("[green]Your domain[/green]", default="general")
        
        prompt = f"""Explain bias types in {domain}:

1. 📚 BIAS CATALOG
   For each bias type:
   - Definition
   - How it occurs
   - Example in {domain}
   - Detection method
   - Mitigation approach

2. 🔗 BIAS RELATIONSHIPS
   - How biases compound
   - Cascade effects

3. 🎯 DOMAIN-SPECIFIC RISKS
   - Common biases in {domain}
   - Industry examples

4. ✅ PREVENTION CHECKLIST
   - Data collection
   - Model development
   - Deployment"""

    console.print("\n[yellow]Analyzing for bias...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("⚖️ Bias Analysis", result, "yellow")

if __name__ == "__main__":
    run()
