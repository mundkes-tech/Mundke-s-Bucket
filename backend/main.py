from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from models.Products import Product
from database_config import session, engine
import models.database_models as db_models

app = FastAPI()

# -----------------------------
# CORS Configuration
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
db_models.Base.metadata.create_all(bind=engine)


# -----------------------------
# Database Dependency
# -----------------------------
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


# -----------------------------
# Home Route
# -----------------------------
@app.get("/")
def greet():
    return {"message": "Hello, World!"}


# -----------------------------
# Get All Products
# -----------------------------
@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(db_models.Product).all()


# -----------------------------
# Get Product By ID
# -----------------------------
@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = (
        db.query(db_models.Product)
        .filter(db_models.Product.id == id)
        .first()
    )

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


# -----------------------------
# Add Product
# -----------------------------
@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    existing_product = (
        db.query(db_models.Product)
        .filter(db_models.Product.id == product.id)
        .first()
    )

    if existing_product:
        raise HTTPException(status_code=400, detail="Product ID already exists")

    db_product = db_models.Product(**product.model_dump())

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return {
        "message": "Product added successfully",
        "product": db_product,
    }


# -----------------------------
# Update Product
# -----------------------------
@app.put("/products/{id}")
def update_product(
    id: int,
    updated_product: Product,
    db: Session = Depends(get_db),
):
    db_product = (
        db.query(db_models.Product)
        .filter(db_models.Product.id == id)
        .first()
    )

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = updated_product.name
    db_product.description = updated_product.description
    db_product.price = updated_product.price
    db_product.quantity = updated_product.quantity

    db.commit()
    db.refresh(db_product)

    return {
        "message": "Product updated successfully",
        "product": db_product,
    }


# -----------------------------
# Delete Product
# -----------------------------
@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = (
        db.query(db_models.Product)
        .filter(db_models.Product.id == id)
        .first()
    )

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(db_product)
    db.commit()

    return {"message": "Product deleted successfully"}