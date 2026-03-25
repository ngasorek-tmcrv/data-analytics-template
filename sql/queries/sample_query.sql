-- sample_query.sql
-- Replace this with your actual query logic.
-- This file is loaded by run_ingestion.py and results saved to data/processed/

SELECT
    GETDATE() AS run_date,
    'Hello from data-analytics-template' AS message
