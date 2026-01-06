import uuid
import random

CUSTOM_FIELDS = [
    ("Priority", "dropdown"),
    ("Effort", "number"),
    ("Status", "dropdown"),
    ("Estimated Time (hrs)", "number")
]

def generate_custom_fields():
    fields = []
    for name, field_type in CUSTOM_FIELDS:
        fields.append({
            "field_id": str(uuid.uuid4()),
            "name": name,
            "field_type": field_type
        })
    return fields

def assign_custom_field_values(tasks, custom_fields):
    values = []
    for task in tasks:
        for field in custom_fields:
            if random.random() < 0.7:  # 70% tasks get value
                val = random.randint(1, 5) if field["field_type"] == "number" else random.choice(["High", "Medium", "Low"]) 
                values.append({
                    "field_id": field["field_id"],
                    "task_id": task["task_id"],
                    "value": str(val)
                })
    return values
