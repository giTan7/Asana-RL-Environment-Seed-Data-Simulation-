import uuid
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# Roles used in organization
ROLES = [
    "Software Engineer",
    "Senior Software Engineer",
    "Engineering Manager",
    "Product Manager",
    "Designer",
    "QA Engineer",
    "Data Scientist",
    "Marketing Manager",
    "Growth Marketer",
    "Sales Manager",
    "Operations Manager"
]

# Departments and weights for realism
DEPARTMENTS = ['Engineering', 'Marketing', 'Product', 'Design', 'Sales']
DEPT_WEIGHTS = [0.4, 0.2, 0.1, 0.1, 0.2]

# Membership roles for users
MEMBER_ROLES = ['Admin', 'Member', 'Guest']
ROLE_WEIGHTS = [0.05, 0.9, 0.05]

NUM_USERS = 5000  # scaled-up number

def generate_organization():
    org_id = str(uuid.uuid4())
    return {
        "organization_id": org_id,
        "name": "Nimbus Labs",
        "domain": "nimbuslabs.ai",
        "created_at": fake.date_time_between(start_date="-2y", end_date="-1y")
    }

def generate_users(organization_id: str, num_users: int = NUM_USERS):
    users = []

    for _ in range(num_users):
        user_id = str(uuid.uuid4())
        first_name = fake.first_name()
        last_name = fake.last_name()
        full_name = f"{first_name} {last_name}"

        # Pick department + membership role with weighted distribution
        department = random.choices(DEPARTMENTS, weights=DEPT_WEIGHTS, k=1)[0]
        membership_role = random.choices(MEMBER_ROLES, weights=ROLE_WEIGHTS, k=1)[0]

        users.append({
            "user_id": user_id,
            "organization_id": organization_id,
            "full_name": full_name,
            "email": f"{first_name.lower()}.{last_name.lower()}@nimbuslabs.ai",
            "role": random.choice(ROLES),        # job title
            "membership_role": membership_role,  # Admin/Member/Guest
            "department": department,            # optional, used internally
            "joined_at": fake.date_time_between(start_date="-1y", end_date="now")
        })

    return users
