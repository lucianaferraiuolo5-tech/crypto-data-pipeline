import requests
import psycopg
import time
import logging
from datetime import datetime

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

cryptos = [
    "bitcoin",
    "ethereum",
    "solana",
    "cardano",
    "ripple"
]

url = "https://api.coingecko.com/api/v3/simple/price"

while True:
    try:
        conn = psycopg.connect(
            host="localhost",
            dbname="financial_pipeline",
            user="postgres",
            password="luciana1527",
            port=5432
        )
        cur = conn.cursor()
        
        params = {
            "ids": ",".join(cryptos),
            "vs_currencies": "usd"
        }
        
        response = requests.get(url,params=params)
        data = response.json()
        
        for crypto in cryptos:
            price = data[crypto]["usd"]
            
            cur.execute(
                """
                INSERT INTO crypto_prices(symbol,price_usd,timestamp)
                VALUES (%s, %s, %s)
                """,
                (crypto.upper(),price,datetime.now())
            )
        
        conn.commit()
        cur.execute("TRUNCATE TABLE crypto_stats")
        cur.execute("""
                    INSERT INTO crypto_stats
                    SELECT
                        symbol,
                        AVG(price_usd),
                        MAX(price_usd),
                        MIN(price_usd),
                        COUNT(*)
                    FROM crypto_prices
                    GROUP BY symbol
                    """)
        
        logging.info(f"Precios guardados correctamente: {datetime.now()}")
        
        cur.close()
        conn.close()
        
    except Exception as e:
        
        logging.error("Error en el pipeline:", e)

    print("Esperando 10 minutos para la proxima ejecución...")        
    
    
    time.sleep(600)
    
