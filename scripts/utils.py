import json, re, os, time, uuid, random
from datetime import datetime

def iso_now():
    return datetime.utcnow().isoformat() + "Z"

def save_json(obj, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def normalize_model_name(name: str) -> str:
    return re.sub(r"\s+", "-", name.strip())

def new_run_id():
    return f"{iso_now()}-{uuid.uuid4().hex[:6]}"
