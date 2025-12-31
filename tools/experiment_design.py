"""Tool 15: Experiment Design Consultant - Design rigorous experiments."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in experimental design and research methodology.

Design types:
- Randomized Controlled Trials
- Factorial designs
- Block designs
- Crossover designs
- Quasi-experimental designs

Key concepts:
- Randomization
- Control groups
- Blinding
- Confounding
- Internal/External validity
- Power analysis
- Effect size"""

def run():
    console.print("[bold cyan]🔬 Experiment Design Consultant[/bold cyan]")
    console.print("[dim]Design rigorous experiments[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["design-experiment", "review-design", "analyze-threats", "learn-designs"],
        default="design-experiment"
    )
    
    if mode == "design-experiment":
        console.print("\n[yellow]Describe your research question:[/yellow]")
        question = get_multiline_input("Enter question (type 'END' when done):")
        
        domain = Prompt.ask("[green]Domain[/green]", default="general")
        constraints = Prompt.ask("[green]Any constraints?[/green]", default="none")
        
        prompt = f"""Design experiment for:

Question: {question}
Domain: {domain}
Constraints: {constraints}

Provide:
1. 🎯 EXPERIMENTAL DESIGN
   - Design type
   - Why this design

2. 📋 DESIGN DETAILS
   - Variables (IV, DV, controls)
   - Groups/conditions
   - Randomization strategy
   - Sample size

3. 🔬 PROCEDURE
   - Step-by-step protocol

4. ⚠️ VALIDITY THREATS
   - Internal validity
   - External validity
   - How to address

5. 📊 ANALYSIS PLAN
   - Statistical tests
   - Expected outcomes

6. 📝 DOCUMENTATION
   - Pre-registration template
   - Protocol outline

7. 💰 RESOURCES
   - Time estimate
   - Budget considerations"""

    elif mode == "review-design":
        console.print("\n[yellow]Describe your experimental design:[/yellow]")
        design = get_multiline_input("Enter design (type 'END' when done):")
        
        prompt = f"""Review experimental design:

{design}

Provide:
1. ✅ STRENGTHS
   - What's good
   - Well-designed aspects

2. ⚠️ WEAKNESSES
   - Issues found
   - Threats to validity

3. 🔧 IMPROVEMENTS
   - Specific changes
   - Priority order

4. 📊 POWER ASSESSMENT
   - Sample size adequacy

5. 📝 RECOMMENDATIONS
   - Key changes needed"""

    elif mode == "analyze-threats":
        console.print("\n[yellow]Describe your study:[/yellow]")
        study = get_multiline_input("Enter study info (type 'END' when done):")
        
        prompt = f"""Analyze validity threats:

Study: {study}

Provide:
1. 🔍 INTERNAL VALIDITY THREATS
   - History
   - Maturation
   - Selection
   - Attrition
   - Testing effects
   - Instrumentation

2. 🌍 EXTERNAL VALIDITY THREATS
   - Population
   - Setting
   - Time

3. 📊 CONSTRUCT VALIDITY
   - Measurement issues

4. 🔧 MITIGATION STRATEGIES
   For each threat:
   - How to address
   - Design modifications

5. ✅ REMAINING RISKS
   - Unavoidable limitations"""

    else:  # learn-designs
        prompt = """Explain experimental designs:

1. 📚 DESIGN TYPES
   For each type:
   - Description
   - When to use
   - Pros/cons
   - Example

   Designs:
   - Randomized Controlled Trial
   - Factorial Design
   - Block Design
   - Crossover Design
   - Quasi-experimental

2. 📊 COMPARISON TABLE
   | Design | Randomization | Control | Internal Validity |

3. 🎯 DECISION GUIDE
   - How to choose

4. 💡 BEST PRACTICES
   - Design tips"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔬 Experiment Design", result, "blue")

if __name__ == "__main__":
    run()
