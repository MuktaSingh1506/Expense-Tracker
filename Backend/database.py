from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

#this is the database url for postgresql
# username:password@localhost/databasename
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:3826@localhost/expTracker"

# pass the database url to the create_engine function
engine = create_engine(SQLALCHEMY_DATABASE_URL)

#this is the session created for the database connection
Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)