from sqlmodel import SQLModel, Field
from typing import Optional 

#Definimos nuestro "Molde" para los productos.
#Al ponder "table=True", SQLModel saba que debe traducir esta Clase a una tabla real en la base de datos.

class Product(SQLModel, table=True):
    #El ID es el identificador único del producto.
    #Optional[int] y default=None significa que la base de datos pondrá el número sola (1, 2, 3, ...).
    id: Optional[int] = Field(default=None, primary_key=True)

    #Atributos básicos del producto
    name: str
    price: float

    "Iventario Actual. especificar"
    stock: int = Field(default=0)

    #¡La clave de justificación del proyecto!!
    #El stock minimo para predecir y alertar cuando pedir mas mercancía.
    min_stock: int = Field(default=5)

