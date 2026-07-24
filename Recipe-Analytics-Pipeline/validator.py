# validator.py
import pandas as pd
import os

os.makedirs("output", exist_ok=True)

df_recipes = pd.read_csv("output/recipe.csv")
df_ingredients = pd.read_csv("output/ingredients.csv")
df_steps = pd.read_csv("output/steps.csv")
df_interactions = pd.read_csv("output/interactions.csv")
df_users = pd.read_csv("output/users.csv", dtype=str)

VALID_DIFFICULTY = {"easy", "medium", "hard"}
VALID_INTERACTION_TYPES = {"view", "like", "cook_attempt"}

issues = []  
valid = 0
invalid = 0
total = len(df_recipes)


for _, r in df_recipes.iterrows():
    rid = r.get("recipe_id")
    errs = []

    
    if not rid or str(rid).strip() == "":
        errs.append("missing recipe_id")

    
    if pd.isna(r.get("title")) or str(r.get("title")).strip() == "":
        errs.append("missing title")

    
    d = str(r.get("difficulty")).lower()
    if d not in VALID_DIFFICULTY:
        errs.append(f"invalid difficulty: {d}")

    
    try:
        pt = float(r.get("prep_time"))
        if pt < 0:
            errs.append("prep_time negative")
    except (TypeError, ValueError):
        errs.append("prep_time missing or not numeric")

   
    try:
        ct = float(r.get("cook_time"))
        if ct < 0:
            errs.append("cook_time negative")
    except (TypeError, ValueError):
        errs.append("cook_time missing or not numeric")

    
    try:
        sv = int(r.get("servings"))
        if sv <= 0:
            errs.append("servings must be > 0")
    except (TypeError, ValueError):
        errs.append("servings missing or not integer")

    
    creator = str(r.get("created_by"))
    if creator not in df_users["user_id"].values:
        errs.append(f"created_by references non-existent user: {creator}")

    
    ing_count = len(df_ingredients[df_ingredients["recipe_id"] == rid])
    if ing_count == 0:
        errs.append("no ingredients")

    
    step_count = len(df_steps[df_steps["recipe_id"] == rid])
    if step_count == 0:
        errs.append("no steps")

    
    if errs:
        invalid += 1
        issues.append(f"{rid}: " + ", ".join(errs))
    else:
        valid += 1


interaction_issues = []
for _, row in df_interactions.iterrows():
    errs = []
    
    iid = row.get("interaction_id")
    rid = row.get("recipe_id")
    uid = row.get("user_id")
    itype = row.get("type")

    if rid not in df_recipes["recipe_id"].values:
        errs.append(f"invalid recipe_id: {rid}")


    if uid not in df_users["user_id"].values:
        errs.append(f"invalid user_id: {uid}")

 
    if itype not in VALID_INTERACTION_TYPES:
        errs.append(f"invalid interaction type: {itype}")

   
    if pd.isna(row.get("timestamp")):
        errs.append("missing timestamp")

    if errs:
        interaction_issues.append(f"{iid}: " + ", ".join(errs))


with open("output/validation_report.txt", "w", encoding="utf-8") as f:

    f.write("VALIDATION REPORT\n")
    f.write("=================\n\n")

    
    f.write("=== Recipe Validation ===\n")
    f.write(f"Total recipes: {total}\n")
    f.write(f"Valid recipes: {valid}\n")
    f.write(f"Invalid recipes: {invalid}\n\n")

    if issues:
        f.write("Recipe Issues:\n")
        for it in issues:
            f.write(it + "\n")
        f.write("\n")

   
    f.write("=== Interaction Validation ===\n")
    f.write(f"Total interactions: {len(df_interactions)}\n")
    f.write(f"Invalid interactions: {len(interaction_issues)}\n\n")

    if interaction_issues:
        f.write("Interaction Issues:\n")
        for it in interaction_issues:
            f.write(it + "\n")

print("Validation complete → output/validation_report.txt")


