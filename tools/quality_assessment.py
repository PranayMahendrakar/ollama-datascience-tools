"""Tool 1: Dataset Quality Assessment Tool - Evaluate dataset quality and issues."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert data quality analyst.

Quality dimensions:
- Completeness (missing values)
- Accuracy (correct values)
- Consistency (no contradictions)
- Timeliness (up-to-date)
- Uniqueness (no duplicates)
- Validity (proper format/range)

Common issues:
- Missing data patterns (MCAR, MAR, MNAR)
- Outliers and anomalies
- Data type mismatches
- Encoding issues
- Duplicate records
- Inconsistent formats"""

def run():
    console.print("[bold cyan]📊 Dataset Quality Assessment Tool[/bold cyan]")
    console.print("[dim]Evaluate dataset quality and identify issues[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["assess-quality", "missing-data", "outliers", "generate-report"],
        default="assess-quality"
    )
    
    if mode == "assess-quality":
        console.print("\n[yellow]Describe your dataset or paste sample/schema:[/yellow]")
        dataset_info = get_multiline_input("Enter dataset info (type 'END' when done):")
        
        data_type = Prompt.ask("[green]Data type[/green]", 
                              choices=["tabular", "time-series", "text", "image-metadata", "mixed"],
                              default="tabular")
        
        prompt = f"""Assess data quality for this dataset:

Type: {data_type}
Dataset info:
{dataset_info}

Provide comprehensive quality assessment:

1. 📊 QUALITY SCORECARD
   | Dimension | Score (1-10) | Issues |
   - Completeness
   - Accuracy
   - Consistency
   - Validity
   - Uniqueness
   - Timeliness

2. 🔍 COMPLETENESS ANALYSIS
   - Missing value patterns
   - Missing data type (MCAR/MAR/MNAR)
   - Impact assessment

3. ⚠️ DATA ISSUES FOUND
   For each issue:
   - Description
   - Severity (🟢🟡🔴)
   - Affected columns/rows
   - Recommended fix

4. 📈 STATISTICAL SUMMARY
   - Distribution concerns
   - Outlier indicators
   - Correlation issues

5. 🔧 CLEANING RECOMMENDATIONS
   Priority order:
   1. Critical fixes
   2. Important improvements
   3. Nice-to-have

6. 💻 PYTHON CODE
   ```python
   # Quality check code
   ```

7. ✅ QUALITY CHECKLIST
   - Pre-analysis checklist"""

    elif mode == "missing-data":
        console.print("\n[yellow]Describe missing data patterns:[/yellow]")
        missing_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Analyze missing data:

{missing_info}

Provide:
1. 📊 MISSING DATA ANALYSIS
   - Pattern identification
   - MCAR/MAR/MNAR assessment

2. 📈 VISUALIZATION SUGGESTIONS
   - How to visualize missingness

3. 🔧 IMPUTATION STRATEGIES
   For each column type:
   - Recommended method
   - Why this method
   - Code example

4. ⚠️ RISKS
   - Bias introduction
   - Information loss

5. 💻 IMPLEMENTATION
   ```python
   # Missing data handling code
   ```"""

    elif mode == "outliers":
        console.print("\n[yellow]Describe your data for outlier analysis:[/yellow]")
        data_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Analyze outliers:

{data_info}

Provide:
1. 🔍 DETECTION METHODS
   - Statistical methods (IQR, Z-score)
   - Domain-specific thresholds
   - ML-based detection

2. 📊 ANALYSIS APPROACH
   - Univariate outliers
   - Multivariate outliers

3. 🤔 OUTLIER TYPES
   - Data errors
   - True extreme values
   - Interesting anomalies

4. 🔧 HANDLING STRATEGIES
   - When to remove
   - When to cap/transform
   - When to keep

5. 💻 CODE
   ```python
   # Outlier detection code
   ```"""

    else:  # generate-report
        console.print("\n[yellow]Describe dataset for quality report:[/yellow]")
        dataset_info = get_multiline_input("Enter info (type 'END' when done):")
        
        prompt = f"""Generate data quality report:

{dataset_info}

Create a formal quality report:

1. 📋 EXECUTIVE SUMMARY
   - Overall quality score
   - Key findings
   - Recommendations

2. 📊 DETAILED METRICS
   - All quality dimensions
   - Statistical summaries

3. ⚠️ ISSUES LOG
   | Issue | Severity | Impact | Fix |

4. 🔧 ACTION PLAN
   - Prioritized fixes
   - Timeline estimate

5. 💻 AUTOMATED CHECKS
   ```python
   # Reusable quality check code
   ```"""

    console.print("\n[yellow]Analyzing data quality...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📊 Data Quality Assessment", result, "blue")
    
    if Prompt.ask("\n[cyan]Save report?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default="data_quality_report.md")
        with open(filename, 'w') as f:
            f.write(f"# Data Quality Report\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
