from sqlalchemy import text
from src.infrastructure.database import engine


try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        print(result.scalar())
        print("Conexion exitosa a postgres")
except Exception as error:
    print("Error al conectar con Postgres")
    print(error)