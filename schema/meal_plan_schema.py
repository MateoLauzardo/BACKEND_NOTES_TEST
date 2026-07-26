
from pydantic import BaseModel
from schema.recipe_schema import RecipeSchema

class MealPlanSchema(BaseModel):
    title: str
    recipe: list[RecipeSchema]