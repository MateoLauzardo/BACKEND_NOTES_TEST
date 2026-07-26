from db import connection
from schema.meal_plan_schema import MealPlanSchema
import json


def save_meal_plan(meal_plan: MealPlanSchema):
    with connection:
        connection.execute(
            "INSERT INTO meal_plans (title, recipes) VALUES (?, ?)",
            (meal_plan.title, json.dumps([r.model_dump() for r in meal_plan.recipe]))
        )

def get_meal_plans() -> list[MealPlanSchema]:
    cursor = connection.cursor()
    cursor.execute("SELECT title, recipes FROM meal_plans")
    rows = cursor.fetchall()
    cursor.close()
    return [MealPlanSchema(title=row[0], recipe=json.loads(row[1])) for row in rows]

