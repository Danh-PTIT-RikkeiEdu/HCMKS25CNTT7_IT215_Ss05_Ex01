from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()


products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]


class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int


@app.post("/products")
def create_product(product: ProductCreate):
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }

    for product in products:
        if product.get("code") == new_product.get("code"):
            raise HTTPException(
                detail = "Code đã tồn tại"
            )
        else:
            products.append(new_product)

            return {
                "status_code": "201 Created",
                "data": new_product
            }