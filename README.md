Crypto Data Pipeline

This project is a simple data engineering pipeline that collects cryptocurrency data from the CoinGecko API and stores it in a PostgreSQL database.

## Technologies

-Python
-PostgreSQL
-Resquest
-Pandas


## Pipeline Steps

1. Fetch cryptocurrency data from CoinGecko API
2. Transfrom the data using pandas
3. Store the results in a PostgreSQL
4. Log pipeline execution

## How to run

Install dependencies:

pip install -r requirements.txt

Run the pipeline:

python crypto_pipeline.py