from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Product CRUD API")

products = [
    {"id": 1, "name": "Keyboard", "price": 500000.0},
    {"id": 2, "name": "Mouse", "price": 300000.0}
]

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, description="Ten san pham khong duoc de trong")
    price: float = Field(..., gt=0, description="Gia ban phai lon hon 0")


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate):
    new_id = products[-1]["id"] + 1 if products else 1
    
    new_product = {
        "id": new_id,
        "name": payload.name,
        "price": payload.price
    }
    
    products.append(new_product)
    return new_product


@app.get("/products")
def get_products():
    return products


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    target_index = -1
    
    for i in range(len(products)):
        if products[i]["id"] == product_id:
            target_index = i
            break  
            
    if target_index == -1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Product not found"
        )
        
    deleted_product = products.pop(target_index)
    
    return {"message": "Delete successfully", "product": deleted_product}