"""Tool 3: Visualization Recommendation Engine - Find the best chart for your data."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in data visualization and visual analytics.

Visualization types:
- Comparison: Bar, grouped bar, radar
- Distribution: Histogram, box plot, violin
- Composition: Pie, stacked bar, treemap
- Relationship: Scatter, bubble, heatmap
- Trend: Line, area, slope chart
- Geospatial: Choropleth, point maps

Libraries: Matplotlib, Seaborn, Plotly, Altair, Bokeh

Consider:
- Data types
- Audience
- Story to tell
- Number of variables
- Data size"""

def run():
    console.print("[bold cyan]📈 Visualization Recommendation Engine[/bold cyan]")
    console.print("[dim]Find the best chart for your data[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["recommend-chart", "improve-viz", "dashboard-design", "code-example"],
        default="recommend-chart"
    )
    
    if mode == "recommend-chart":
        goal = Prompt.ask(
            "[green]What do you want to show?[/green]",
            choices=["comparison", "distribution", "trend", "relationship", "composition", "other"],
            default="comparison"
        )
        
        console.print("\n[yellow]Describe your data:[/yellow]")
        data_desc = get_multiline_input("Enter data description (type 'END' when done):")
        
        audience = Prompt.ask("[green]Audience[/green]",
                             choices=["technical", "business", "general", "academic"],
                             default="business")
        
        prompt = f"""Recommend visualization:

Goal: {goal}
Audience: {audience}
Data: {data_desc}

Provide:
1. 🎯 TOP RECOMMENDATION
   - Chart type
   - Why it's best

2. 🔄 ALTERNATIVES
   - 2-3 other options
   - When each is better

3. 📊 VISUAL GUIDE
   ```
   ASCII representation of recommended chart
   ```

4. 🎨 DESIGN TIPS
   - Color choices
   - Labels and titles
   - Accessibility

5. ⚠️ AVOID
   - Common mistakes
   - Chart types to avoid

6. 💻 CODE
   ```python
   import matplotlib.pyplot as plt
   import seaborn as sns
   # Visualization code
   ```

7. 📚 VARIATIONS
   - Interactive version
   - Print version"""

    elif mode == "improve-viz":
        console.print("\n[yellow]Describe your current visualization:[/yellow]")
        viz_desc = get_multiline_input("Enter description (type 'END' when done):")
        
        console.print("\n[dim]Paste your visualization code (optional):[/dim]")
        code = get_multiline_input("Enter code (or 'END' to skip):")
        
        prompt = f"""Improve this visualization:

Description: {viz_desc}
{"Code:" + chr(10) + "```python" + chr(10) + code + chr(10) + "```" if code.strip() else ""}

Provide:
1. 📊 CURRENT ASSESSMENT
   - What works
   - Issues identified

2. ✨ IMPROVEMENTS
   - Visual design
   - Data presentation
   - Accessibility

3. 🎨 BETTER VERSION
   ```python
   # Improved visualization code
   ```

4. 💡 PRO TIPS
   - Advanced techniques"""

    elif mode == "dashboard-design":
        console.print("\n[yellow]Describe your dashboard needs:[/yellow]")
        needs = get_multiline_input("Enter requirements (type 'END' when done):")
        
        prompt = f"""Design a dashboard:

Requirements:
{needs}

Provide:
1. 📋 DASHBOARD LAYOUT
   ```
   ASCII layout mockup
   ```

2. 📊 RECOMMENDED CHARTS
   For each metric:
   - Chart type
   - Placement rationale

3. 🎨 DESIGN PRINCIPLES
   - Color scheme
   - Hierarchy
   - Interactivity

4. 💻 IMPLEMENTATION
   - Tool recommendation (Plotly Dash, Streamlit, etc.)
   - Code structure

5. ⚡ PERFORMANCE
   - Large data handling
   - Refresh strategies"""

    else:  # code-example
        chart_type = Prompt.ask("[green]What chart type?[/green]")
        library = Prompt.ask("[green]Library[/green]",
                            choices=["matplotlib", "seaborn", "plotly", "altair"],
                            default="seaborn")
        
        prompt = f"""Create visualization example:

Chart: {chart_type}
Library: {library}

Provide:
1. 📊 BASIC EXAMPLE
   ```python
   # Basic {chart_type} in {library}
   ```

2. ✨ STYLED EXAMPLE
   ```python
   # Publication-ready version
   ```

3. 🔧 CUSTOMIZATION
   - Common modifications
   - Parameters to adjust

4. 💡 TIPS
   - Best practices
   - Common gotchas"""

    console.print("\n[yellow]Generating visualization recommendation...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📈 Visualization Recommendation", result, "magenta")

if __name__ == "__main__":
    run()
