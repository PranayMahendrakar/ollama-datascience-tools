"""Tool 9: A/B Testing Advisor - Design and analyze A/B tests."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in experimentation and A/B testing.

Key concepts:
- Hypothesis formulation
- Sample size calculation
- Randomization
- Statistical power
- Significance testing
- Effect size
- Multiple testing correction
- Novelty effects

Best practices:
- Run tests to completion
- Avoid peeking
- Segment analysis
- Document everything"""

def run():
    console.print("[bold cyan]🧪 A/B Testing Advisor[/bold cyan]")
    console.print("[dim]Design and analyze A/B tests[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["design-test", "calculate-sample", "analyze-results", "troubleshoot"],
        default="design-test"
    )
    
    if mode == "design-test":
        console.print("\n[yellow]Describe your A/B test:[/yellow]")
        test_desc = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Design A/B test:

{test_desc}

Provide:
1. 🎯 HYPOTHESIS
   - H₀ and H₁
   - Primary metric
   - Secondary metrics

2. 📊 TEST DESIGN
   - Control vs Treatment
   - Randomization unit
   - Test duration

3. 🔢 SAMPLE SIZE
   - Required per variant
   - Power assumptions

4. ⚠️ GUARDRAILS
   - Metrics to monitor
   - Stopping rules

5. 📋 IMPLEMENTATION CHECKLIST
   - Pre-launch checks
   - During-test monitoring

6. 💻 ANALYSIS CODE
   ```python
   # A/B test analysis template
   ```"""

    elif mode == "calculate-sample":
        baseline = Prompt.ask("[green]Baseline conversion rate (%)[/green]", default="5")
        mde = Prompt.ask("[green]Minimum detectable effect (%)[/green]", default="10")
        
        prompt = f"""Calculate A/B test sample size:

Baseline rate: {baseline}%
MDE: {mde}% relative lift
Power: 80%
Significance: 5%

Provide:
1. 🔢 SAMPLE SIZE
   - Per variant
   - Total required

2. 📅 DURATION ESTIMATE
   - With traffic assumptions

3. 📊 POWER CURVES
   - Sample vs Power
   - Sample vs MDE

4. 💻 CODE
   ```python
   from statsmodels.stats.power import ...
   # Sample size calculation
   ```

5. 💡 OPTIMIZATION
   - Reduce sample size strategies"""

    elif mode == "analyze-results":
        console.print("\n[yellow]Paste your test results:[/yellow]")
        results = get_multiline_input("Enter results (type 'END' when done):")
        
        prompt = f"""Analyze A/B test results:

{results}

Provide:
1. 📊 STATISTICAL ANALYSIS
   - Test statistic
   - P-value
   - Confidence interval

2. 🎯 DECISION
   - Winner or no winner
   - Confidence level

3. 📈 EFFECT SIZE
   - Absolute lift
   - Relative lift

4. 🔍 SEGMENT ANALYSIS
   - Subgroup considerations

5. ⚠️ VALIDITY CHECKS
   - Sample ratio mismatch
   - Novelty effects

6. 📝 RECOMMENDATION
   - Ship or iterate?"""

    else:  # troubleshoot
        issue = Prompt.ask("[green]What issue are you facing?[/green]")
        
        prompt = f"""Troubleshoot A/B test issue: {issue}

Provide:
1. 🔍 DIAGNOSIS
   - Likely causes
   - How to verify

2. 🔧 SOLUTIONS
   - Fix options
   - Best approach

3. 🛡️ PREVENTION
   - Avoid in future

4. 📚 BEST PRACTICES
   - Related guidelines"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🧪 A/B Testing Advisor", result, "magenta")

if __name__ == "__main__":
    run()
