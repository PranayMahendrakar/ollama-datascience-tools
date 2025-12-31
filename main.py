#!/usr/bin/env python3
"""
Ollama Data Science Tools - 15 AI-Powered Data Science Assistants
Run: python main.py
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt

console = Console()

TOOLS = {
    1: ("Dataset Quality Assessment", "tools.quality_assessment", "Evaluate dataset quality and issues"),
    2: ("Feature Selection Assistant", "tools.feature_selection", "Select the best features"),
    3: ("Visualization Recommender", "tools.viz_recommender", "Find the best chart for your data"),
    4: ("ML Model Explainer", "tools.model_explainer", "Understand and explain ML models"),
    5: ("Data Bias Detection", "tools.bias_detection", "Identify and mitigate biases"),
    6: ("Hypothesis Formulation Guide", "tools.hypothesis_guide", "Formulate and test hypotheses"),
    7: ("Statistics Method Selector", "tools.stats_selector", "Choose the right statistical method"),
    8: ("Data Collection Planner", "tools.collection_planner", "Plan effective data collection"),
    9: ("A/B Testing Advisor", "tools.ab_testing", "Design and analyze A/B tests"),
    10: ("Regression Analysis Assistant", "tools.regression_assistant", "Guide regression modeling"),
    11: ("Dataset Augmentation Strategist", "tools.augmentation_strategist", "Expand and balance datasets"),
    12: ("Time Series Analysis Coach", "tools.timeseries_coach", "Guide time series modeling"),
    13: ("Preprocessing Pipeline Builder", "tools.preprocessing_builder", "Build robust pipelines"),
    14: ("Classification Model Recommender", "tools.classification_recommender", "Choose best classification model"),
    15: ("Experiment Design Consultant", "tools.experiment_design", "Design rigorous experiments"),
}

def show_menu():
    console.clear()
    console.print(Panel.fit(
        "[bold cyan]📊 Ollama Data Science Tools[/bold cyan]\n"
        "[dim]15 AI-Powered Tools for Data Scientists[/dim]",
        border_style="cyan"
    ))
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Tool", style="green", width=35)
    table.add_column("Description", style="dim")
    
    for num, (name, _, desc) in TOOLS.items():
        table.add_row(str(num), name, desc)
    
    table.add_row("0", "Exit", "Quit the application")
    console.print(table)
    console.print()

def run_tool(choice: int):
    if choice == 0:
        console.print("[yellow]Goodbye! Happy analyzing! 📊[/yellow]")
        sys.exit(0)
    
    if choice not in TOOLS:
        console.print("[red]Invalid choice. Please try again.[/red]")
        return
    
    name, module_path, _ = TOOLS[choice]
    console.print(f"\n[bold green]Starting {name}...[/bold green]\n")
    
    try:
        module = __import__(module_path, fromlist=['run'])
        module.run()
    except ImportError as e:
        console.print(f"[red]Error loading module: {e}[/red]")
    except Exception as e:
        console.print(f"[red]Error running tool: {e}[/red]")
    
    console.print("\n[dim]Press Enter to return to menu...[/dim]")
    input()

def main():
    try:
        import ollama
        ollama.list()
        console.print("[green]✓ Ollama connected successfully[/green]\n")
    except Exception as e:
        console.print(f"[red]✗ Ollama not running. Please start Ollama first.[/red]")
        console.print(f"[dim]Run: ollama serve[/dim]\n")
        sys.exit(1)
    
    while True:
        show_menu()
        try:
            choice = IntPrompt.ask("Select a tool", default=0)
            run_tool(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Goodbye![/yellow]")
            break

if __name__ == "__main__":
    main()
