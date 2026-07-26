from schema.recipe_schema import RecipeSchema
from storage.recipe_storage import add_recipe, list_recipes

def create_recipe(recipe_data: dict):
    recipe = RecipeSchema(**recipe_data)
    add_recipe(recipe)
    return recipe

def get_all_recipes():
    return list_recipes()
    