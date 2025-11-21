#  init_firestore.py
import firebase_admin
from firebase_admin import credentials, firestore
import random
import datetime

cred = credentials.Certificate("serviceAccount.json")
firebase_admin.initialize_app(cred)
db = firestore.client()


seed_recipe = {
    "recipe_id": "r_seed_veg_biryani",
    "title": "Vegetable Biryani",
    "description": "Aromatic vegetable biryani made with layered basmati rice, spices, and vegetable gravy cooked on dum.",
    "difficulty": "medium",
    "prep_time": 20,
    "cook_time": 45,
    "servings": 4,
    "created_by": "u_seed_chef",
    "tags": ["indian", "vegetarian", "biryani", "rice", "main-course"],
    "created_at": datetime.datetime.now().isoformat(),

    "ingredients": [
        {"name": "Basmati rice", "quantity": "1 cup (200 g)"},
        {"name": "Water", "quantity": "4 cups"},
        {"name": "Salt", "quantity": "1/2 teaspoon"},
        {"name": "Oil", "quantity": "1 teaspoon"},
        {"name": "Bay leaf", "quantity": "1"},
        {"name": "Cloves", "quantity": "3"},
        {"name": "Green cardamom", "quantity": "2"},
        {"name": "Cinnamon", "quantity": "1 small stick (2 cm)"},
        {"name": "Carrot", "quantity": "1/2 cup"},
        {"name": "Peas", "quantity": "1/4 cup"},
        {"name": "Beans", "quantity": "1/2 cup"},
        {"name": "Cauliflower", "quantity": "1/2 cup"},
        {"name": "Potato", "quantity": "1/2 cup"},
        {"name": "Oil (gravy)", "quantity": "2 tablespoons"},
        {"name": "Ghee", "quantity": "1 tablespoon"},
        {"name": "Onion (sliced)", "quantity": "1 medium"},
        {"name": "Tomato (chopped)", "quantity": "1 medium"},
        {"name": "Ginger-garlic paste", "quantity": "1 tablespoon"},
        {"name": "Curd / Yogurt", "quantity": "1/4 cup"},
        {"name": "Turmeric powder", "quantity": "1/4 teaspoon"},
        {"name": "Red chili powder", "quantity": "1/2 teaspoon"},
        {"name": "Coriander powder", "quantity": "1 teaspoon"},
        {"name": "Garam masala", "quantity": "1/2 teaspoon"},
        {"name": "Biryani masala", "quantity": "1 teaspoon"},
        {"name": "Salt (gravy)", "quantity": "1 teaspoon"},
        {"name": "Mint leaves", "quantity": "2 tablespoons"},
        {"name": "Coriander leaves", "quantity": "2 tablespoons"},
        {"name": "Warm milk", "quantity": "2 tablespoons"},
        {"name": "Saffron", "quantity": "3-4 strands (optional)"}
    ],

    "steps": [
        "Take a large bowl and add 1 cup basmati rice.",
        "Wash the rice 3-4 times until water is clear.",
        "Add fresh water and soak the rice for 20 minutes.",
        "Take a cooking pot and add 4 cups water.",
        "Add salt, oil, bay leaf, cloves, cardamom, and cinnamon.",
        "Turn stove to high and bring the water to a boil.",
        "Drain soaked rice and add it into the boiling pot.",
        "Cook until the rice is 70% done (rice should be soft on outside but firm inside).",
        "Turn off heat.",
        "Drain the water and keep the rice aside in the pot.",
        "Take a deep pan or kadai.",
        "Add 2 tbsp oil and 1 tbsp ghee. Turn stove to medium heat.",
        "Add sliced onion. Cook for 5 minutes until light brown.",
        "Add 1 tbsp ginger-garlic paste. Cook for 1 minute.",
        "Add chopped tomato. Cook for 3 minutes until soft.",
        "Add spice powders: 1/4 tsp turmeric, 1/2 tsp red chili, 1 tsp coriander, 1/2 tsp garam masala, 1 tsp biryani masala.",
        "Mix for 30 seconds.",
        "Add vegetables (carrot, peas, beans, cauliflower, potato) into the pan.",
        "Add yogurt and 1 tsp salt.",
        "Add 1/4 cup water.",
        "Cover the pan with a lid. Cook on medium heat for 10 minutes until vegetables are soft.",
        "Take a large biryani pot.",
        "Add half of the vegetable gravy into the pot.",
        "Add half of the cooked rice over the vegetables.",
        "Sprinkle mint and coriander.",
        "Add the remaining vegetable gravy.",
        "Add the remaining rice.",
        "Pour warm milk with saffron on top (optional).",
        "Close the biryani pot with a tight lid.",
        "Place the pot on the stove and set heat to low.",
        "Cook for 15 minutes (Dum cooking).",
        "Turn off heat and rest for 5 minutes.",
        "Open the lid.",
        "Mix the biryani gently.",
        "Serve hot."
    ]
}


db.collection("recipes").document(seed_recipe["recipe_id"]).set(seed_recipe)

titles = [
    "Paneer Butter Masala", "Chicken Curry", "Vegan Pasta", "Mushroom Soup",
    "Chocolate Cake", "Vada Pav", "Egg Fried Rice", "Grilled Sandwich",
    "Aloo Paratha", "Tomato Soup", "Chole Bhature", "Idli Sambar",
    "Dosa", "Veg Pizza", "Fruit Salad"
]

for i, t in enumerate(titles):
    rid = f"r_{i+1:03d}"
    recipe = {
        "recipe_id": rid,
        "title": t,
        "description": f"Synthetic recipe for {t}.",
        "difficulty": random.choice(["easy", "medium", "hard"]),
        "prep_time": random.randint(5, 30),
        "cook_time": random.randint(5, 40),
        "servings": random.randint(1, 6),
        "created_by": "u_001",
        "created_at": datetime.datetime.now().isoformat(),
        "ingredients": [{"name": f"Ingredient {j}", "quantity": "1 unit"} for j in range(5)],
        "steps": [f"Perform step {x}" for x in range(1, 5)]
    }
    db.collection("recipes").document(rid).set(recipe)


users = [
    {"user_id": "u_seed_chef", "name": "Shruti Joshi", "email": "shruti@example.com"},
    {"user_id": "u_001", "name": "Maya Singh", "email": "maya@example.com"},
    {"user_id": "u_002", "name": "Rohan Patel", "email": "rohan@example.com"},
]

for u in users:
    db.collection("users").document(u["user_id"]).set(u)


all_rids = ["r_seed_veg_biryani"] + [f"r_{i:03d}" for i in range(1, 16)]


recipe_titles = {"r_seed_veg_biryani": "Vegetable Biryani"}
for i, t in enumerate(titles):
    rid = f"r_{i+1:03d}"
    recipe_titles[rid] = t

for r in all_rids:
    for _ in range(random.randint(20, 80)):
        iid = f"x_{random.randint(1,999999)}"
        interaction = {
            "interaction_id": iid,
            "user_id": random.choice(["u_seed_chef", "u_001", "u_002"]),
            "recipe_id": r,
            "recipe_title": recipe_titles.get(r, "UNKNOWN"),  # Added recipe title
            "type": random.choice(["view", "like", "cook_attempt"]),
            "timestamp": datetime.datetime.now().isoformat()
        }
        db.collection("interactions").document(iid).set(interaction)

print("Firestore seeded successfully with recipe titles in interactions!")
