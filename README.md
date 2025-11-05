# ETL pipeline for Amazon 2024 Annual Report

## Setup environment

Firstly, create venv and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Optional: you can change `src/config.py` for choosing output directory, change max workers number, batch size etc.

## Run the pipeline

```bash
python src/main.py data/Amazon-2024-Annual-Report.pdf
```

The result will be in `result/` directory, divided by ranges, like:
```
result
├── pages_0-32
├── pages_32-64
└── pages_64-96
```

There might me txt files - for raw text, and csv files for table data.

## Run unit tests

```
pytest -v
```