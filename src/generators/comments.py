import uuid
import random
from faker import Faker

fake = Faker()

def generate_comments(tasks, users, max_comments_per_task=3):
    comments = []
    for task in tasks:
        for _ in range(random.randint(0, max_comments_per_task)):
            user = random.choice(users)
            comments.append({
                "comment_id": str(uuid.uuid4()),
                "task_id": task["task_id"],
                "user_id": user["user_id"],
                "content": fake.sentence(),
                "created_at": fake.date_time_between(start_date="-6mo", end_date="now")
            })
    return comments
