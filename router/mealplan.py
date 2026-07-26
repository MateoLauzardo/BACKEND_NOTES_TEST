from service.meal_plan_service import create_meal_plan, get_meal_plans

from fastapi import APIRouter, Request


bp = APIRouter()


@bp.post("/make_mealplan", status_code=201)
async def create_meal_plan_endpoint(request: Request):
    # turns json data into a meal plan -> python .json()
    meal_plan_data = await request.json()
    meal_plan = create_meal_plan(meal_plan_data)
    return meal_plan

@bp.get("/get_mealplan")
async def get_meal_plans_endpoint():
    meal_plans = get_meal_plans()
    return meal_plans