"""Tool 11: Dataset Augmentation Strategist - Expand and balance your datasets."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in data augmentation and synthetic data generation.

Augmentation types:
- Tabular: SMOTE, ADASYN, random oversampling
- Image: rotation, flip, crop, color jitter
- Text: synonym replacement, back-translation
- Time series: jittering, scaling, window slicing

Considerations:
- Class imbalance
- Data diversity
- Avoiding data leakage
- Validation strategy
- Domain appropriateness"""

def run():
    console.print("[bold cyan]🔄 Dataset Augmentation Strategist[/bold cyan]")
    console.print("[dim]Expand and balance your datasets[/dim]\n")
    
    data_type = Prompt.ask(
        "[green]Data type[/green]",
        choices=["tabular", "image", "text", "time-series"],
        default="tabular"
    )
    
    mode = Prompt.ask(
        "[green]What's your goal?[/green]",
        choices=["balance-classes", "increase-data", "add-diversity", "synthetic-data"],
        default="balance-classes"
    )
    
    console.print("\n[yellow]Describe your dataset:[/yellow]")
    data_desc = get_multiline_input("Enter description (type 'END' when done):")
    
    prompt = f"""Recommend augmentation strategy:

Data type: {data_type}
Goal: {mode}
Dataset: {data_desc}

Provide:
1. 🎯 RECOMMENDED APPROACH
   - Best technique(s) for {data_type}
   - Why this approach

2. 📊 TECHNIQUES COMPARISON
   | Technique | Pros | Cons | Best For |

3. 💻 IMPLEMENTATION
   ```python
   # Augmentation code for {data_type}
   ```

4. ⚠️ CAUTIONS
   - Pitfalls to avoid
   - Data leakage risks

5. ✅ VALIDATION STRATEGY
   - How to validate augmentation
   - Train/test split considerations

6. 📈 EXPECTED IMPACT
   - Performance improvements
   - When it helps most

7. 🔧 HYPERPARAMETERS
   - Key parameters to tune
   - Recommended values"""

    console.print("\n[yellow]Generating strategy...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔄 Augmentation Strategy", result, "green")

if __name__ == "__main__":
    run()
