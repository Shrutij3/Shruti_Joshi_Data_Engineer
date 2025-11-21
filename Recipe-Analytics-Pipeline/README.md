# Firebase-Based Recipe Analytics Pipeline

## Overview
This project provides a **complete analytics pipeline** for recipe data stored in Firebase Firestore. It includes:
   1. Seeding Firestore with **recipes, users, and interactions**.  
   2. Exporting Firestore collections into a local JSON file.  
   3. Extracting and transforming Firestore data into CSVs for analysis.  
   4. Performing **analytics on recipes, ingredients, interactions**, and generating charts.  
   5. Validating the dataset for consistency and correctness.  

---
## Project Structure
├── init_firestore.py

├── export_firestore.py

├── etl.py

├── analytics.py

├── validator.py

├── serviceAccount.json

├── output/

│   ├── recipe.csv

│   ├── ingredients.csv

│   ├── steps.csv

│   ├── interactions.csv

│   ├── users.csv

│   ├── charts/

│   │   ├── chart_01_top_ingredients.png

│   │   ├── chart_02_prep_time_per_recipe.png

│   │   ├── chart_03_difficulty_distribution.png

│   │   └── ...

│   ├── analytics_summary.md

│   └── validation_report.txt

____

## Data Model


### **Recipes Collection**

| Field | Description |
| --- | --- |
| recipe_id | Unique recipe identifier |
| title, description | Basic metadata |
| difficulty | easy / medium / hard |
| prep_time, cook_time, servings | Time + quantity details |
| created_by | User who created recipe |
| tags | List of category tags |
| ingredients | List of {name, quantity} |
| steps | Sequential instruction text |
| created_at | Timestamp |

### **Users Collection**

| Field | Description |
| --- | --- |
| user_id | Unique user identifier |
| name, email | User profile fields |

### **Interactions Collection**

| Field | Description |
| --- | --- |
| interaction_id | Unique event ID |
| user_id | Reference to Users |
| recipe_id | Reference to Recipes |
| recipe_title | Included for analytics convenience |
| type | view / like / cook_attempt |
| timestamp | Time of interaction |
---

Seed Recipe
-----------

The project includes **one manually created real recipe (seed recipe)** added before generating synthetic data.\
This ensures the dataset contains at least one realistic entry for analytics.

____

ETL Process Overview
--------------------

The ETL pipeline (`etl.py`) performs:

### **Extract**

-   Reads Firestore export (`firestore_export.json`)

### **Transform**

-   Flattens nested lists (ingredients, steps)

-   Normalizes interactions

-   Ensures consistent schema

### **Load**

Saves CSVs into `output/`:

-   recipe.csv

-   ingredients.csv

-   steps.csv

-   users.csv

-   interactions.csv

These files are used for analytics.

____

Setup Instructions
------------------

### 1\. Install dependencies

`pip install -r requirements.txt`

### 2\. Firebase setup

1.  Go to **Firebase Console → Project Settings → Service Accounts**.

2.  Click **"Generate New Private Key"**.

3.  Download the JSON file and rename it to **`serviceAccount.json`**.

4.  Place it in the **project root directory**.

5.  **Do NOT upload this file to GitHub**.


### 3\. Run scripts in order:

#### **(1) Seed Database**

`python init_firestore.py`

Adds:

-   1 real seed recipe

-   Synthetic recipes

-   Users

-   Random interactions (views, likes, cook_attempts)

#### **(2) Export Firestore**

`python export_firestore.py`

Creates:

-   `firestore_export.json`

#### **(3) ETL: Convert JSON to CSV**

`python etl.py`

Outputs:

-   CSV files in `/output`

#### **(4) Analytics**

`python analytics.py`

Generates:

-   10+ charts

-   analytics_summary.md

#### **(5) Validation**

`python validator.py`

Outputs:

-   validation_report.txt

____

Analytics generates insights such as:

-   Top ingredients used across recipes

-   Most viewed recipes

-   Prep-time comparison chart

-   Difficulty distribution

-   Top users by interactions

-   Ingredients commonly found in high-like recipes

-   Engagement on seed recipe

-   Top cook-attempted recipes
____
**Limitations:**
1. Most recipes and interactions are synthetic, so analytics may not reflect real-world behavior.
2. Small dataset may make averages, correlations, and rankings less accurate.
3. Ingredients and steps for synthetic recipes are simplified placeholders.
4. Requires a valid Firebase service account and Firestore access.



\
**Author**

Shruti Sanjay Joshi

