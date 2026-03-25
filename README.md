# data-analytics-template

A reusable Python + SQL project template for data analytics workflows at Thor Motor Coach.

## Structure

```
data-analytics-template/
├── data/
│   ├── raw/          # Raw source data (never modify)
│   ├── processed/    # Cleaned/transformed data
│   └── exports/      # Final outputs ready for distribution
├── sql/
│   ├── queries/      # Ad-hoc and scheduled queries
│   ├── views/        # SQL view definitions
│   └── stored_procs/ # Stored procedures
├── src/
│   ├── ingestion/    # Pull data from sources (DB, APIs, files)
│   ├── transformation/ # Clean, merge, reshape data
│   └── reporting/    # Generate outputs (Excel, PDF, charts)
├── notebooks/        # Jupyter notebooks for exploration
├── config/           # Connection strings, environment config
├── tests/            # Unit tests
└── docs/             # Project documentation
```

## Setup

```bash
pip install -r requirements.txt
cp config/config.example.yaml config/config.yaml
# Edit config.yaml with your DB credentials
python src/ingestion/run_ingestion.py
```

## Usage

1. Place raw data in `data/raw/`
2. Run ingestion scripts to pull from SQL sources
3. Run transformation to clean and merge
4. Run reporting to generate final outputs in `data/exports/`
