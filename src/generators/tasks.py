import uuid
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

TASK_PREFIXES = {
    "Engineering": ["Implement", "Fix", "Refactor", "Optimize", "Document"],
    "Marketing": ["Plan", "Design", "Launch", "Analyze", "Research"],
    "Operations": ["Audit", "Schedule", "Report", "Coordinate", "Review"]
}

SECTION_COMPLETION_PROB = {
    "To Do": 0.1,
    "In Progress": 0.5,
    "Done": 0.95
}

def next_friday(base_date=None):
    """Return next Friday from base_date or today."""
    if base_date is None:
        base_date = datetime.now()
    days_ahead = 4 - base_date.weekday()  # Monday=0 ... Friday=4
    if days_ahead < 0:
        days_ahead += 7
    return base_date + timedelta(days=days_ahead)

def generate_tasks(projects, sections, team_memberships, users, tasks_per_project=10):
    tasks = []
    subtasks = []

    # Map team_id -> user_ids
    team_to_users = {}
    for membership in team_memberships:
        team_to_users.setdefault(membership["team_id"], []).append(membership["user_id"])

    # Map project_id -> sections
    project_to_sections = {}
    for section in sections:
        project_to_sections.setdefault(section["project_id"], []).append(section)

    for project in projects:
        team_users = team_to_users.get(project["team_id"], [])
        project_sections = project_to_sections.get(project["project_id"], [])

        for _ in range(tasks_per_project):
            task_id = str(uuid.uuid4())
            section = random.choice(project_sections)
            project_type = project["project_type"]

            # 15% tasks unassigned
            assignee_id = random.choice(team_users) if team_users and random.random() > 0.15 else None

            # Task name
            prefix = random.choice(TASK_PREFIXES.get(project_type, ["Do"]))
            name = f"{prefix} {fake.bs().title()}"

            # Description
            description = fake.paragraph(nb_sentences=random.randint(1, 3))

            # Created at: within last 6 months
            created_at = fake.date_time_between(start_date="-6M", end_date="now")

            # Due date: 1-60 days after created, adjusted to nearest Friday
            due_date = created_at + timedelta(days=random.randint(7, 60))
            due_date = next_friday(due_date)

            # Completion probability based on section
            completion_prob = SECTION_COMPLETION_PROB.get(section["name"], 0.5)
            completed = random.random() < completion_prob
            completed_at = created_at + timedelta(days=random.randint(1, 14)) if completed else None

            tasks.append({
                "task_id": task_id,
                "project_id": project["project_id"],
                "section_id": section["section_id"],
                "assignee_id": assignee_id,
                "name": name,
                "description": description,
                "due_date": due_date,
                "completed": completed,
                "created_at": created_at,
                "completed_at": completed_at
            })

            # Subtasks: 20-30% of tasks get 1-3 subtasks
            if random.random() < 0.25:
                for _ in range(random.randint(1, 3)):
                    subtask_id = str(uuid.uuid4())
                    sub_assignee = random.choice(team_users) if team_users and random.random() > 0.15 else None
                    sub_completed = random.random() < 0.5
                    subtasks.append({
                        "subtask_id": subtask_id,
                        "parent_task_id": task_id,
                        "assignee_id": sub_assignee,
                        "name": f"Subtask: {fake.bs().title()}",
                        "completed": sub_completed,
                        "created_at": created_at + timedelta(days=random.randint(0, 3)),
                        "completed_at": (created_at + timedelta(days=random.randint(1, 7)) if sub_completed else None)
                    })

    return tasks, subtasks
