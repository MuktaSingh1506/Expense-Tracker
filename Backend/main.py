from fastapi import Depends ,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model import product

from database import Sessionlocal, engine
import database_model

from sqlalchemy.orm import session

# // object of FastAPI class is created
app = FastAPI()

# CORS - cross origin  , to connect backend with fronted 
app.add_middleware(
    CORSMiddleware,
        allow_origins= ["http://localhost:3000"],
        allow_methods=["*"]
)


#to create the tables in the database
database_model.Base.metadata.create_all(bind=engine)



# get , post , put , delete , patch 
#access home page .get("/") , a wrapper @app.get("/") , root to home page
@app.get("/")
def greet():
   
    return "message: Hello, World!"


def get_db():
    db = Sessionlocal()
    # try -finally block is used to ensure that the database session is closed after use, even if an exception occurs during the execution of the code within the try block. This is important for resource management and preventing potential memory leaks or connection issues.
    try:
        yield db
    finally:
        db.close()


#list of products?
products = [
    product(id=1, name="Product 1", price=10.99, description="This is product 1", quantity=50),
    product(id=2, name="Product 2", price=19.99, description="This is product 2", quantity=10),
]
#to get the initial data in the database, from the above product list 
def init_db():
    db = Sessionlocal()
    count = db.query(database_model.Product).count()
    if count == 0:
        for p in products:
            # db_product = database_model.Product(id=p.id, name=p.name, price=p.price, description=p.description)
            db.add(database_model.Product(**p.model_dump()))
    db.commit()
    db.close()

init_db()




#get all products
@app.get("/products")
def get_All_products(db: session = Depends(get_db)):
    #db: Sessionlocal = Depends(get_db) is the dependency injection that allows us to get the database session from the get_db function.

    db_products = db.query(database_model.Product).all()
    return db_products

#get a product by id
@app.get("/products/{id}")
def get_product_by_id(id: int, db: session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        return db_product
    return "error: Product not found"

#add a new product to the list of products
#using the post method to add a new product to the list of products
@app.post("/products")
def create_product(product: product, db: session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product


#update a product by id
#using the put method to update a product by id
@app.put("/products/{id}")
def update_product(id: int, product: product, db: session = Depends(get_db)):

    # 1st - check if product exsist 
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
    # 2nd -  if the product exists, update its attributes with the new values from the request body
        db_product.name = product.name
        db_product.price = product.price                  
        db_product.description = product.description
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated successfully"
    else:
        return "error: Product not found"

#delete a product by id
@app.delete("/products/{id}")
def delete_product(id: int , db: session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    else:
        return "error: Product not found"