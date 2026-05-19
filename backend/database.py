from sqlmodel import SQLModel, create_engine

#1. Elegimos el nombre del archivo donde se guardará nuestra base de datos 
sqlite_file_name = "inventory.db"

#2. Creamos la "dirección" para que Python sepa dónde está ese archivo
sqlite_url = f"sqlite:///{sqlite_file_name}"

#3. Creamos el "Motor" (Engine).
#El "echo=True" sirve para que nos avise por la terminal cada movimiento que hace)
engine = create_engine(sqlite_url, echo=True)

#4. Cramos una función constructora.
# Esta función leeraá los planos de nuestros productos y construirá los "estantes"
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)