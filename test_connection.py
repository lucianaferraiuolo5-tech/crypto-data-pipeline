import psycopg

try:
    conn = psycopg.connect(
        host="localhost",
        dbname="financial_pipeline",
        user="postgres",
        password="luciana1527",
        port=5432
    )

    cur = conn.cursor()

    cur.execute("""
        INSERT INTO crypto_prices (symbol, price_usd, timestamp)
        VALUES ('BTC', 50000, NOW());
    """)

    conn.commit()

    print("Dato insertado correctamente en PostgreSQL")

    cur.close()
    conn.close()

except Exception as e:
    print("Error:", e)