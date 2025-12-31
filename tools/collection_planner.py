"""Tool 8: Data Collection Strategy Planner - Plan effective data collection."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in research design and data collection methodology.

Collection methods:
- Surveys and questionnaires
- Interviews
- Observations
- Experiments
- Web scraping
- API data
- Sensor data
- Administrative records

Design considerations:
- Sampling strategy
- Sample size
- Bias mitigation
- Data quality
- Ethics and consent
- Storage and privacy"""

def run():
    console.print("[bold cyan]📋 Data Collection Strategy Planner[/bold cyan]")
    console.print("[dim]Plan effective data collection[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["plan-collection", "sampling-strategy", "survey-design", "quality-assurance"],
        default="plan-collection"
    )
    
    if mode == "plan-collection":
        console.print("\n[yellow]Describe your research/project:[/yellow]")
        project = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Create data collection plan:

Project: {project}

Provide:
1. 🎯 DATA REQUIREMENTS
   - What data is needed
   - Variables to collect

2. 📋 COLLECTION METHOD
   - Recommended approach
   - Why this method

3. 👥 SAMPLING PLAN
   - Target population
   - Sampling method
   - Sample size

4. 📅 TIMELINE
   - Collection phases
   - Milestones

5. ⚠️ RISKS & MITIGATION
   - Potential issues
   - Solutions

6. ✅ QUALITY CONTROLS
   - Validation steps
   - Data checks

7. 📝 DOCUMENTATION
   - Data dictionary template
   - Codebook structure

8. 🔒 ETHICS
   - Consent requirements
   - Privacy considerations"""

    elif mode == "sampling-strategy":
        population = Prompt.ask("[green]Target population[/green]")
        goal = Prompt.ask("[green]Analysis goal[/green]")
        
        prompt = f"""Design sampling strategy:

Population: {population}
Goal: {goal}

Provide:
1. 🎯 RECOMMENDED METHOD
   - Sampling type
   - Justification

2. 📊 SAMPLE SIZE
   - Calculation
   - Power considerations

3. 🔄 ALTERNATIVES
   - Other approaches
   - Trade-offs

4. ⚠️ BIAS RISKS
   - Selection bias
   - Non-response bias

5. 💻 IMPLEMENTATION
   ```python
   # Sampling code
   ```"""

    elif mode == "survey-design":
        topic = Prompt.ask("[green]Survey topic[/green]")
        
        prompt = f"""Design survey for: {topic}

Provide:
1. 📋 SURVEY STRUCTURE
   - Sections
   - Flow

2. ❓ QUESTION TYPES
   - Recommended types
   - When to use each

3. ✅ BEST PRACTICES
   - Question wording
   - Response options
   - Avoid leading questions

4. 📊 SCALES
   - Measurement scales
   - Reliability

5. 🔧 VALIDATION
   - Pilot testing
   - Quality checks

6. 📝 EXAMPLE QUESTIONS
   - Sample items"""

    else:  # quality-assurance
        console.print("\n[yellow]Describe your data collection process:[/yellow]")
        process = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Create QA plan:

Process: {process}

Provide:
1. ✅ QUALITY CHECKLIST
   - Pre-collection checks
   - During-collection checks
   - Post-collection checks

2. 📊 VALIDATION RULES
   - Data validation
   - Consistency checks

3. ⚠️ ERROR HANDLING
   - Common errors
   - Resolution procedures

4. 📝 DOCUMENTATION
   - Required records
   - Audit trail"""

    console.print("\n[yellow]Planning...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📋 Data Collection Plan", result, "cyan")

if __name__ == "__main__":
    run()
