from fastapi import FastAPI
from model import Product


app= FastAPI()

@app.get('/')
def home():
    return "Hello world...........!"



Products = [
    Product(id=1,name="Phone", description= "This one nord3 phone", price = 38000.15, quantity = 2),
    Product(id=2,name="Laptop", description= "This one nord3 phone", price = 38000.15, quantity = 2),
    Product(id=3,name="Cycle", description= "This one nord3 phone", price = 38000.15, quantity = 2)
]


# list all the products
@app.get('/products')
def get_all_products():
    return Products

# list specific product
@app.get('/product/{id}')
def get_specific_product(id:int):
    for product in Products:
        if product.id == id:
            return product
        else: 
            return "Product not found"
        
@app.post('/product')
def add_product(product: Product):
    Products.append(product)
    return Products
    

@app.put('/product')
def update_product(id:int, product:Product):
    for i in range(len(Products)):
        if Products[i].id == id:
            Products[i] = product
            return "Product updated successfully]"
        else:
            return "Product not found"
            
@app.delete('/product')
def delete_product(id:int):
    for i in range(len(Products)):
        if Products[i].id == id:
            del Products[i]
            return "Product Deleted successfully]"
        else:
            return "Product not found"
            