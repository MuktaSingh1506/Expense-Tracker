#this model is for the sql database in postgresql
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base 


Base  = declarative_base()
#this function will create the class we can use to inherit the functionality

class Product(Base):
    #base is from sqlalchemy

    #add the table name 
    __tablename__ = "products"

    #table structure with columns id, name, price, description
    id = Column(Integer , primary_key=True , index = True)
    name = Column(String(100))
    price = Column(Float)
    description = Column(String(200))
    quantity = Column(Integer)