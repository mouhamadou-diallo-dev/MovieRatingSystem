
import os
import oracledb
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    connection = oracledb.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        service_name=os.getenv("DB_SERVICE")
    )

    return connection


if __name__ == "__main__":
    conn = get_connection()
    print("Connexion à Oracle réussie !")
    conn.close()
    print("Connexion fermée.")
