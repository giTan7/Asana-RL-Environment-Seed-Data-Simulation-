import uuid
import random

TAG_NAMES = ["High Priority", "Low Priority", "Bug", "Feature", "Urgent", "Research", "Marketing", "Design", "Review"]

def generate_tags():
    tags = []
    for name in TAG_NAMES:
        tags.append({
            "tag_id": str(uuid.uuid4()),
            "name": name
        })
    return tags

def assign_tags_to_tasks(tasks, tags):
    task_tags = []
    for task in tasks:
        # Randomly assign 0-3 tags per task
        for tag in random.sample(tags, random.randint(0, 3)):
            task_tags.append({
                "task_id": task["task_id"],
                "tag_id": tag["tag_id"]
            })
    return task_tags
