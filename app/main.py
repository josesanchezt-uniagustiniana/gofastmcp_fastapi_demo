import uvicorn
from fastapi import FastAPI, HTTPException  # Corregido aquí
from fastmcp import FastMCP
import os

from app.schemas import ProductResponse, Product

app = FastAPI(
    title="E-commerce API",
    description="Esta es una API para gestionar productos de una tienda online.",
    version="1.0.0",
    contact={
        "name": "Soporte Técnico",
        "email": "admin@tienda.com",
    },
)

# Esto obliga a FastMCP a no imprimir nada que ensucie la conexión
os.environ["FASTMCP_LOG_LEVEL"] = "ERROR"
# Elimina el argumento dev_verbose
mcp = FastMCP("E-commerce API")

# In-memory database
products_db = {
    1: ProductResponse(id=1, name="Laptop", price=999.99, category="Electronics"),
    2: ProductResponse(id=2, name="Mouse", price=29.99, category="Electronics"),
    3: ProductResponse(id=3, name="Desk Chair", price=299.99, category="Furniture"),
}
next_id = 4

@mcp.tool()
@app.get("/products", response_model=list[ProductResponse])
def list_products(category: str | None = None, max_price: float | None = None):
    products = list(products_db.values())
    if category:
        products = [p for p in products if p.category == category]
    if max_price:
        products = [p for p in products if p.price <= max_price]
    return products

@mcp.tool()
@app.get(
    "/products/{product_id}",
    response_model=ProductResponse,
    tags=["Productos"], # Agrupa los endpoints por categorías en Swagger
    summary="Obtener un producto por ID"
)
def get_product(product_id: int):
    if product_id not in products_db:
        # Ahora esto lanzará un error 404 real en formato JSON
        raise HTTPException(status_code=404, detail="Product not found")
    return products_db[product_id]

@mcp.tool()
@app.post("/products", response_model=ProductResponse)
def create_product(product: Product):
    global next_id
    product_response = ProductResponse(id=next_id, **product.model_dump())
    products_db[next_id] = product_response
    next_id += 1
    return product_response

@mcp.tool()
@app.put("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: Product):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Product not found")

    updated_product = ProductResponse(id=product_id, **product.model_dump())
    products_db[product_id] = updated_product
    return updated_product

@mcp.tool()
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Product not found")
    del products_db[product_id]
    return {"message": "Product deleted"}


import sys  # Importamos sys para leer los argumentos de la terminal

if __name__ == "__main__":
    # Si escribes: python app/main.py mcp
    if len(sys.argv) > 1 and sys.argv[1] == "mcp":
        print("Iniciando en modo MCP (Herramientas para IA)...")
        mcp.run()

    # Por defecto o si escribes: python app/main.py api
    else:
        print("Iniciando en modo API (Swagger en http://localhost:8000/docs)...")
        uvicorn.run(app, host="0.0.0.0", port=8000)