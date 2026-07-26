from schema.meal_plan_schema import MealPlanSchema
from storage.meal_plan_storage import save_meal_plan, get_meal_plans as list_meal_plans

def create_meal_plan(meal_plan_data: dict):
    meal_plan = MealPlanSchema(**meal_plan_data)
    save_meal_plan(meal_plan)
    return meal_plan

def get_meal_plans():
    return list_meal_plans()
