from fastapi import FastAPI
from app.schemas.products import ProductCreate

app = FastAPI(
    title="Products API",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/products")
def get_products():
    return {"message": "List of products"}


@app.get("/products/{product_id}")
def get_product(product_id: int):
    return {
        "message": "Product details",
        "product_id": product_id
    }


@app.post("/products", status_code=201)
def create_product(product: ProductCreate):
    return {
        "message": "Product created",
        "product": product
    }