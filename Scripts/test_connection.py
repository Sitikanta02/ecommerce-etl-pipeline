from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://postgres:Sinu%401206@localhost:5432/ecommerce"
)

conn = engine.connect()

print("Database Connected Successfully!")

conn.close()