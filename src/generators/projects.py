import uuid
from faker import Faker
import random

fake = Faker()

SECTION_NAMES = ["To Do", "In Progress", "Done"]
PROJECT_TYPES = ["Engineering", "Marketing", "Operations"]

# Department-specific project templates
PROJECT_TEMPLATES = {
    "Engineering": ["Core Infra Q1", "API Refactor", "Backend Optimization", "Feature Launch"],
    "Marketing": ["Holiday Campaign", "Social Media Strategy", "Email Blast", "Brand Refresh"],
    "Operations": ["Process Audit", "Customer Onboarding", "Internal Tooling"]
}

ARCHIVE_PROB = 0.15  # 10–15% projects archived

def generate_projects(teams: list, projects_per_team: int = 3):
    """
    Generate projects and sections for each team.
    Returns: list of projects, list of sections
    """
    projects = []
    sections = []

    for team in teams:
        for i in range(projects_per_team):
            project_id = str(uuid.uuid4())
            project_type = PROJECT_TYPES[i % len(PROJECT_TYPES)]

            # Pick project name from department templates
            project_name = random.choice(PROJECT_TEMPLATES[project_type])
            created_at = fake.date_time_between(start_date="-1y", end_date="now")

            # Randomly archive some projects
            archived = random.random() < ARCHIVE_PROB

            projects.append({
                "project_id": project_id,
                "team_id": team["team_id"],
                "name": project_name,
                "project_type": project_type,
                "created_at": created_at,
                "archived": archived
            })

            # Generate sections for this project
            for pos, sec_name in enumerate(SECTION_NAMES):
                section_id = str(uuid.uuid4())
                sections.append({
                    "section_id": section_id,
                    "project_id": project_id,
                    "name": sec_name,
                    "position": pos
                })

    return projects, sections
