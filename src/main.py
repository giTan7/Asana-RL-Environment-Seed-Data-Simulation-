from pathlib import Path
import sqlite3
import os

from utils.db import initialize_database
from generators.users import generate_organization, generate_users
from generators.teams import generate_teams, generate_team_memberships
from generators.projects import generate_projects
from generators.tasks import generate_tasks
from generators.tags import generate_tags, assign_tags_to_tasks
from generators.custom_fields import generate_custom_fields, assign_custom_field_values
from generators.comments import generate_comments


def insert_organization(conn, org):
    conn.execute(
        """
        INSERT INTO organizations (organization_id, name, domain, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (org["organization_id"], org["name"], org["domain"], org["created_at"]),
    )


def insert_users(conn, users):
    conn.executemany(
        """
        INSERT INTO users (user_id, organization_id, full_name, email, role, joined_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        [(u["user_id"], u["organization_id"], u["full_name"], u["email"], u["role"], u["joined_at"])
         for u in users],
    )


def insert_teams(conn, teams):
    conn.executemany(
        """
        INSERT INTO teams (team_id, organization_id, name, created_at)
        VALUES (?, ?, ?, ?)
        """,
        [(t["team_id"], t["organization_id"], t["name"], t["created_at"]) for t in teams],
    )


def insert_team_memberships(conn, memberships):
    conn.executemany(
        """
        INSERT INTO team_memberships (team_id, user_id)
        VALUES (?, ?)
        """,
        [(m["team_id"], m["user_id"]) for m in memberships],
    )


def insert_projects(conn, projects):
    conn.executemany(
        """
        INSERT INTO projects (project_id, team_id, name, project_type, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        [(p["project_id"], p["team_id"], p["name"], p["project_type"], p["created_at"]) for p in projects],
    )


def insert_sections(conn, sections):
    conn.executemany(
        """
        INSERT INTO sections (section_id, project_id, name, position)
        VALUES (?, ?, ?, ?)
        """,
        [(s["section_id"], s["project_id"], s["name"], s["position"]) for s in sections],
    )


def insert_tasks(conn, tasks):
    conn.executemany(
        """
        INSERT INTO tasks (task_id, project_id, section_id, assignee_id, name, description, due_date, completed, created_at, completed_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [(t["task_id"], t["project_id"], t["section_id"], t["assignee_id"], t["name"], t["description"],
          t["due_date"], t["completed"], t["created_at"], t["completed_at"]) for t in tasks],
    )


def insert_subtasks(conn, subtasks):
    conn.executemany(
        """
        INSERT INTO subtasks (subtask_id, parent_task_id, assignee_id, name, completed, created_at, completed_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [(s["subtask_id"], s["parent_task_id"], s["assignee_id"], s["name"], s["completed"],
          s["created_at"], s["completed_at"]) for s in subtasks],
    )


def main():
    base_dir = Path(__file__).resolve().parent.parent
    output_dir = base_dir / "output"
    output_dir.mkdir(exist_ok=True)

    db_path = output_dir / "asana_simulation.sqlite"
    schema_path = base_dir / "schema.sql"

    if os.path.exists(db_path):
        os.remove(db_path)

    initialize_database(db_path=str(db_path), schema_path=str(schema_path))
    conn = sqlite3.connect(db_path)

    # Organization
    org = generate_organization()
    insert_organization(conn, org)

    # Users
    users = generate_users(org["organization_id"], num_users=5000)
    insert_users(conn, users)

    # Teams & Memberships
    teams = generate_teams(org["organization_id"], num_teams=50)
    memberships = generate_team_memberships(teams, users)
    insert_teams(conn, teams)
    insert_team_memberships(conn, memberships)

    # Projects & Sections
    projects, sections = generate_projects(teams, projects_per_team=3)
    insert_projects(conn, projects)
    insert_sections(conn, sections)

    # Tasks & Subtasks
    tasks, subtasks = generate_tasks(projects, sections, memberships, users, tasks_per_project=10)
    insert_tasks(conn, tasks)
    insert_subtasks(conn, subtasks)

    # Tags
    tags = generate_tags()
    task_tags = assign_tags_to_tasks(tasks, tags)
    conn.executemany("INSERT INTO tags (tag_id, name) VALUES (?, ?)", [(t["tag_id"], t["name"]) for t in tags])
    conn.executemany("INSERT INTO task_tags (task_id, tag_id) VALUES (?, ?)", [(tt["task_id"], tt["tag_id"]) for tt in task_tags])

    # Custom Fields
    custom_fields = generate_custom_fields()
    custom_field_values = assign_custom_field_values(tasks, custom_fields)
    conn.executemany("INSERT INTO custom_fields (field_id, name, field_type) VALUES (?, ?, ?)",
                     [(f["field_id"], f["name"], f["field_type"]) for f in custom_fields])
    conn.executemany("INSERT INTO custom_field_values (field_id, task_id, value) VALUES (?, ?, ?)",
                     [(v["field_id"], v["task_id"], v["value"]) for v in custom_field_values])

    # Comments
    comments = generate_comments(tasks, users)
    conn.executemany(
        "INSERT INTO comments (comment_id, task_id, user_id, content, created_at) VALUES (?, ?, ?, ?, ?)",
        [(c["comment_id"], c["task_id"], c["user_id"], c["content"], c["created_at"]) for c in comments]
    )

    # Commit &  check
    conn.commit()
    cursor = conn.cursor()
    tables = [
        "users", "teams", "team_memberships", "projects", "sections",
        "tasks", "subtasks", "comments", "custom_fields", "custom_field_values", "tags", "task_tags"
    ]
    print("\n--- Check ---")
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        print(f"{table}: {cursor.fetchone()[0]} rows")

    conn.close()
    print("\nDatabase generation completed!")


if __name__ == "__main__":
    main()
