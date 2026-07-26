from service.recipe_service import create_recipe, get_all_recipes

from fastapi import APIRouter, Request

bp = APIRouter()


@bp.post("/make_recipe", status_code=201)
async def create_recipe_endpoint(request: Request):
    recipe_data = await request.json()
    recipe = create_recipe(recipe_data)
    return recipe


@bp.get("/get_recipes")
async def get_recipes_endpoint():
    recipes = get_all_recipes()
    return recipes