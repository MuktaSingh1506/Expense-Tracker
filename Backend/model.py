from pydantic import BaseModel

class product(BaseModel):
    #defined a dictionary or a class with attributes id, name, price, description
    id: int
    name: str
    price: float
    description: str
    quantity: int

    #constructor for the class product to initialize the attributes 
    #for pydantic BaseModel, we don't need to define an explicit __init__ method, as it is automatically handled by Pydantic. The commented-out __init__ method below is unnecessary and can be removed.
    # def __init__(self, id: int, name: str, price: float, description: str):
    #     self.id = id
    #     self.name = name
    #     self.price = price
    #     self.description = description