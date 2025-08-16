# Import typing support for optional query parameters
# 'Union' allows us to say: "this variable can be either type A or type B"
# In this case: 'q' can be a string or None.
from typing import Union

# Import FastAPI class from the fastapi package
# FastAPI is a modern, high-performance web framework for building APIs with Python.
from fastapi import FastAPI

# Create an instance of the FastAPI class
# This 'app' is the main application object that will handle requests and responses.
app = FastAPI()


# ------------------------------
# 1) Root Endpoint ("/")
# ------------------------------
# This function runs whenever a GET request is made to "/"
# Example: http://127.0.0.1:8000/
@app.get("/")
def read_root():
    # Returns a JSON response {"Hello": "World"}
    return {"Hello": "World"}


# ------------------------------
# 2) Item Endpoint ("/items/{item_id}")
# ------------------------------
# Path Parameters:
# - item_id: required and must be an integer.
#
# Query Parameters:
# - q: optional, can be a string or None (default None).
#
# Example:
#   http://127.0.0.1:8000/items/5?q=test
#   --> item_id = 5, q = "test"
#
#   http://127.0.0.1:8000/items/10
#   --> item_id = 10, q = None
@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    # Returns both the item_id (from path) and q (from query string, if provided)
    return {"item_id": item_id, "q": q}
