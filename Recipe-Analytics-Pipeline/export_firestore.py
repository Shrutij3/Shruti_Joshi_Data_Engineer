# export_firestore.py
import firebase_admin
from firebase_admin import credentials, firestore
import json
cred = credentials.Certificate("serviceAccount.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

def export_collection(name):
    return [doc.to_dict() for doc in db.collection(name).stream()]

data = {
    "recipes": export_collection("recipes"),
    "users": export_collection("users"),
    "interactions": export_collection("interactions"),
}

with open("firestore_export.json","w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("Export complete -> firestore_export.json")
