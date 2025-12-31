"""Tool 6: Hypothesis Formulation Guide - Formulate and test data hypotheses."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in research methodology and hypothesis testing.

Hypothesis components:
- Null hypothesis (H₀)
- Alternative hypothesis (H₁)
- Variables (independent, dependent, confounding)
- Effect direction
- Statistical test selection

Good hypotheses are:
- Testable
- Specific
- Falsifiable
- Based on theory or observation"""

def run():
    console.print("[bold cyan]🔬 Hypothesis Formulation Guide[/bold cyan]")
    console.print("[dim]Formulate and test research hypotheses[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["formulate", "test-selection", "power-analysis", "interpret"],
        default="formulate"
    )
    
    if mode == "formulate":
        console.print("\n[yellow]Describe your research question:[/yellow]")
        question = get_multiline_input("Enter question (type 'END' when done):")
        
        prompt = f"""Formulate hypotheses for:

Research question: {question}

Provide:
1. 🎯 HYPOTHESES
   - H₀ (null): 
   - H₁ (alternative):
   - Direction: one-tailed or two-tailed

2. 📊 VARIABLES
   - Independent variable(s)
   - Dependent variable(s)
   - Confounding variables to control

3. 🧪 TESTABLE PREDICTIONS
   - Specific, measurable outcomes

4. 📈 STATISTICAL APPROACH
   - Recommended test
   - Assumptions to check

5. 💻 CODE TEMPLATE
   ```python
   from scipy import stats
   # Hypothesis testing template
   ```"""

    elif mode == "test-selection":
        console.print("\n[yellow]Describe your data and hypothesis:[/yellow]")
        data_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Select appropriate statistical test:

{data_info}

Provide:
1. 🎯 RECOMMENDED TEST
   - Test name
   - Why this test

2. 📋 ASSUMPTIONS
   - Required assumptions
   - How to check each

3. 🔄 ALTERNATIVES
   - If assumptions violated
   - Non-parametric options

4. 💻 IMPLEMENTATION
   ```python
   # Statistical test code
   ```

5. 📊 INTERPRETATION GUIDE
   - What results mean"""

    elif mode == "power-analysis":
        effect_size = Prompt.ask("[green]Expected effect size[/green]", 
                                choices=["small", "medium", "large", "unknown"],
                                default="medium")
        
        prompt = f"""Conduct power analysis:

Expected effect: {effect_size}

Provide:
1. 📊 SAMPLE SIZE CALCULATION
   - Required n for 80% power
   - Required n for 90% power

2. 🔢 EFFECT SIZE GUIDANCE
   - Cohen's conventions
   - Domain-specific considerations

3. 💻 CODE
   ```python
   from statsmodels.stats.power import ...
   # Power analysis code
   ```

4. 📈 POWER CURVES
   - Trade-offs visualization"""

    else:  # interpret
        console.print("\n[yellow]Paste your statistical results:[/yellow]")
        results = get_multiline_input("Enter results (type 'END' when done):")
        
        prompt = f"""Interpret these results:

{results}

Provide:
1. 📊 INTERPRETATION
   - What results mean
   - Statistical vs practical significance

2. 🎯 DECISION
   - Reject or fail to reject H₀
   - Confidence level

3. ⚠️ CAVEATS
   - Limitations
   - What we can't conclude

4. 📝 REPORT LANGUAGE
   - How to write this up"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔬 Hypothesis Guide", result, "blue")

if __name__ == "__main__":
    run()
