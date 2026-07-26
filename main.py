from contextlib import asynccontextmanager

from fastapi import FastAPI

from db import create_meal_plans_table, create_recipes_table
from router import mealplan, recipe


@asynccontextmanager
async def lifespan(app: FastAPI):
    # runs once on startup, before the first request arrives
    create_recipes_table()
    create_meal_plans_table()
    yield


app = FastAPI(lifespan=lifespan)

# mount each router so its endpoints become real URLs
app.include_router(recipe.bp)
app.include_router(mealplan.bp)
