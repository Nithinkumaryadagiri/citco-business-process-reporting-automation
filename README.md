# Business Process Reporting and SLA Automation

> Synthetic learning project built to practise role relevant engineering and analysis. It uses invented example data only and is not production or employer work.

Automates operational reporting for fund administration workflows, calculating SLA breaches, queue ageing and team throughput for Excel and Power BI style review packs.

## What it does
- Validates and scores example records with explicit, explainable rules.
- Produces structured output that an analyst or support engineer can review, prioritise and hand over.
- Keeps human review visible for uncertain, high risk or incomplete cases instead of hiding them behind automation.
- Runs offline with the Python standard library only.

## Architecture
```mermaid
flowchart LR
    A[Example input records] --> B[Validation and scoring rules]
    B --> C[Structured findings]
    C --> D[Prioritised actions]
    C --> E[Human review queue]
```

## Run
```bash
python3 main.py
python3 -m pytest -q
```

## Technologies practised
Python, Excel reporting concepts, Power BI concepts, SLA metrics, Jira concepts.

## Limitations
Rules and thresholds are illustrative. A production version would need real source schemas, access controls, monitoring, agreed service levels and validation with domain owners.
