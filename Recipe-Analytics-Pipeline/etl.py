# etl.py
import json, os, uuid
import pandas as pd

def gid(prefix):
    return f"{prefix}_{uuid.uuid4().hex[:8]}"

with open("firestore_export.json","r", encoding="utf-8") as f:
    data = json.load(f)

os.makedirs("output", exist_ok=True)

recipes_out = []
ingredients_out = []
steps_out = []

for r in data.get("recipes", []):
    recipes_out.append({
        "recipe_id": r.get("recipe_id"),
        "title": r.get("title"),
        "description": r.get("description",""),
        "difficulty": r.get("difficulty"),
        "prep_time": r.get("prep_time"),
        "cook_time": r.get("cook_time"),
        "servings": r.get("servings"),
        "created_by": r.get("created_by"),
        "created_at": r.get("created_at"),
        "tags": "|".join(r.get("tags",[])) if isinstance(r.get("tags",[]), list) else r.get("tags","")
    })
    for idx, ing in enumerate(r.get("ingredients",[]) or [], start=1):
        ingredients_out.append({
            "ingredient_id": gid("ing"),
            "recipe_id": r.get("recipe_id"),
            "name": ing.get("name") if isinstance(ing, dict) else str(ing),
            "quantity": ing.get("quantity") if isinstance(ing, dict) else "",
            "order": idx
        })
    for idx, st in enumerate(r.get("steps",[]) or [], start=1):
        steps_out.append({
            "step_id": gid("stp"),
            "recipe_id": r.get("recipe_id"),
            "order": idx,
            "instruction": st
        })

pd.DataFrame(recipes_out).to_csv("output/recipe.csv", index=False)
pd.DataFrame(ingredients_out).to_csv("output/ingredients.csv", index=False)
pd.DataFrame(steps_out).to_csv("output/steps.csv", index=False)
pd.DataFrame(data.get("interactions",[])).to_csv("output/interactions.csv", index=False)
pd.DataFrame(data.get("users",[])).to_csv("output/users.csv", index=False)

print("ETL complete -> output/*.csv files created")
