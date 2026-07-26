# pydantic is a data validation library that allows you to define data models using Python classes.
from pydantic import BaseModel

class RecipeSchema(BaseModel):
    title: str
    ingredients: list[str]
    instructions: str
    