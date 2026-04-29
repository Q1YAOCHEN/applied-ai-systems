# Text-to-SQL Claude Agent

Lightweight Text-to-SQL agent workflow using Claude API, SQLite, prompt engineering, SQL validation, execution-based evaluation, and failure-mode logging.

This module extends the Text-to-SQL fine-tuning work in this portfolio with an API-based LLM agent workflow. It is designed for agent-engineering and workflow-automation roles where the core work is prompt design, tool/data integration, response validation, evaluation, and iteration.

## What It Does

- Sends natural-language database questions to Claude.
- Grounds the prompt with a small SQLite schema.
- Asks Claude to return read-only SQL.
- Validates that the SQL is safe and parseable before execution.
- Executes valid SQL against a local sample database.
- Evaluates task success across a small benchmark set.
- Logs generated SQL, execution results, and failure modes.

## Files

```text
claude_text_to_sql_agent.py     Claude API agent and SQL validation logic
evaluate_agent.py              Batch evaluation runner
sample_db.py                   Creates a local SQLite sample database
sample_questions.json          Evaluation prompts and expected SQL intent notes
requirements.txt               Minimal Python dependencies
```

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Set your Anthropic API key:

```bash
set ANTHROPIC_API_KEY=your_api_key_here
```

Create the sample database:

```bash
python sample_db.py
```

Run one query:

```bash
python claude_text_to_sql_agent.py "Which customers spent more than 100 dollars?"
```

Run the evaluation set:

```bash
python evaluate_agent.py
```

## Portfolio Focus

This project demonstrates:

- LLM API integration
- Prompt design and system instructions
- Tool-style database access
- Response validation before execution
- Evaluation using task success, SQL validity, and failure-mode analysis
- Documentation for maintainable AI-agent workflows

## Safety Notes

The agent only allows read-only `SELECT` queries. It rejects SQL containing write operations such as `INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, or multiple statements.
