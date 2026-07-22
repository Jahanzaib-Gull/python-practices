
from fastapi import FastAPI, Request
from app.mockdata import products
from app.dtos import Product_DTO


app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Backend Engineer Journey Started"}


@app.get("/contact")
async def contact():
    return {"message": "Contact us at example@email.com"}

@app.get("/products")
async def get_products():
    return products

# path params
@app.get("/products/{product_id}")   
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"message": "Product not found"}


# query params using ?

@app.get("/greet")
def greet_user(request:Request):
    query_params = dict(request.query_params)
    print(query_params)
    return {"message": f"Hello{query_params.get('name')}, ! You are{query_params.get('age')}."}


# ways to send data : body, headers-request, query params, path params


# different types of https methods 

@app.post("/create_product")
def create_product(data: Product_DTO):
    data = data.model_dump()
    products.append(data)
    return {"message": "Product created successfully", "products": products }





@app.put("/update_product/{product_id}")
def update_product(product_id: int, data: Product_DTO):
    for index,product in enumerate(products):
        if product.get("id") == product_id:
            products[index] = data.model_dump()
            return {"message": "Product updated successfully", "product": data}
    return {"message": "Product not found"}


@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):
    for index,product in enumerate(products):
        if product.get("id") == product_id:
            deleted_product = products.pop(index)
            return {"message": "Product deleted successfully", "deleted_product": deleted_product}
    return {"message": "Product not found"}


# pydantic