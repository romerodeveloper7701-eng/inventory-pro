from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware # <-- 1. Importamos al cadenero
from sqlmodel import Session, select
from database import create_db_and_tables, engine
import models

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("⏳ Conectando a la base de datos...")
    create_db_and_tables()
    print("✅ Base de datos lista y estantes construidos.")
    yield
    print("🛑 Servidor apagado correctamente.")

app = FastAPI(title="Inventory Pro API", lifespan=lifespan)

# --- 2. CONFIGURAMOS AL CADENERO (CORS) ---
# Le decimos que deje pasar a cualquiera ("*") para que no te bloquee mientras desarrollas
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"], 
)

# --- 1. BIENVENIDA ---
@app.get("/")
def read_root():
    return {"mensaje": "¡Bienvenido al backend de INVENTORY PRO!"}

# --- 2. CREAR (POST) ---
@app.post("/productos/")
def crear_producto(producto: models.Product):
    with Session(engine) as session:
        session.add(producto)
        session.commit()
        session.refresh(producto)
        return producto

# --- 3. LEER (GET) ---
@app.get("/productos/")
def leer_productos():
    with Session(engine) as session:
        statement = select(models.Product)
        resultados = session.exec(statement).all()
        return resultados

# --- 4. ACTUALIZAR (PUT) ---
@app.put("/productos/{producto_id}")
def actualizar_producto(producto_id: int, producto_actualizado: models.Product):
    with Session(engine) as session:
        producto_db = session.get(models.Product, producto_id)
        if not producto_db:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        
        producto_db.name = producto_actualizado.name
        producto_db.price = producto_actualizado.price
        producto_db.stock = producto_actualizado.stock
        producto_db.min_stock = producto_actualizado.min_stock
        
        session.add(producto_db)
        session.commit()
        session.refresh(producto_db)
        return producto_db

# --- 5. BORRAR (DELETE) ---
@app.delete("/productos/{producto_id}")
def borrar_producto(producto_id: int):
    with Session(engine) as session:
        producto_db = session.get(models.Product, producto_id)
        if not producto_db:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        
        session.delete(producto_db)
        session.commit()
        return {"mensaje": "Producto eliminado exitosamente"}