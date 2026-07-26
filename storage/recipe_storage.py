from db import connection
from schema.recipe_schema import RecipeSchema
import json

def add_recipe(recipe: RecipeSchema):
    
    with connection:
        connection.execute(
            "INSERT INTO recipes (title, ingredients, instructions) VALUES (?, ?, ?)",
            (recipe.title, json.dumps(recipe.ingredients), recipe.instructions)
        )


def list_recipes():
    cursor = connection.cursor()
    cursor.execute("SELECT id, title, ingredients, instructions FROM recipes")
    rows = cursor.fetchall()
    cursor.close()
    return [RecipeSchema(title=row[1], ingredients=json.loads(row[2]), instructions=row[3]) for row in rows]