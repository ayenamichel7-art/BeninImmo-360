# Initialise la base de données et crée les tables
from app.database import engine, Base

def init_db():
    Base.metadata.create_all(bind=engine)
    print("Base de données initialisée.")

if __name__ == "__main__":
    init_db()
