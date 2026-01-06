import uuid
import random
from faker import Faker

fake = Faker()

TEAM_NAMES = [
    "Product Development",
    "Backend Engineering",
    "Frontend Engineering",
    "Design",
    "QA & Testing",
    "Marketing",
    "Sales",
    "Operations",
    "Data Science",
    "Customer Success"
]

def generate_teams(organization_id: str, num_teams: int = 50):
    teams = []
    for i in range(num_teams):
        team_id = str(uuid.uuid4())
        name = TEAM_NAMES[i % len(TEAM_NAMES)]
        teams.append({
            "team_id": team_id,
            "organization_id": organization_id,
            "name": name,
            "created_at": fake.date_time_between(start_date="-2y", end_date="-1y")
        })
    return teams


def generate_team_memberships(teams: list, users: list, min_per_team=10, max_per_team=50):
    """
    Assign users randomly to teams.
    """
    memberships = []

    for team in teams:
        team_size = random.randint(min_per_team, max_per_team)
        team_users = random.sample(users, min(team_size, len(users)))
        for user in team_users:
            memberships.append({
                "team_id": team["team_id"],
                "user_id": user["user_id"]
            })
    return memberships
