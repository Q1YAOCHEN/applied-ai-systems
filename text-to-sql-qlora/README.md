# Text-to-SQL QLoRA

LLM fine-tuning experiments for text-to-SQL generation using QLoRA. The project compares baseline and fine-tuned outputs through saved predictions and metrics.

## Contents

- `texttosql_qlorav2_updated.ipynb` contains the QLoRA workflow.
- `texttosql_3b.ipynb` contains an additional model-size experiment.
- `text_to_sql_baseline.ipynb` contains an earlier baseline text-to-SQL workflow.
- `artifacts/` and `artifacts_7b/` contain baseline and fine-tuned predictions plus metric comparisons.

## Results Snapshot

```text
Fine-tuned QLoRA run:
parse_rate: 0.0 -> 0.9
keyword_f1: 0.019 -> 0.729

7B artifact run:
exact_match: 0.025 -> 0.1
parse_rate: 0.4 -> 0.975
```

## Focus

- LLM fine-tuning
- QLoRA / PEFT workflow
- Text-to-SQL generation
- Baseline vs fine-tuned evaluation
