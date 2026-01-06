-- =========================
-- ORGANIZATION & USERS
-- =========================

CREATE TABLE organizations (
    organization_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    domain TEXT,
    created_at TIMESTAMP
);

CREATE TABLE users (
    user_id TEXT PRIMARY KEY,
    organization_id TEXT,
    full_name TEXT,
    email TEXT,
    role TEXT,
    joined_at TIMESTAMP,
    FOREIGN KEY (organization_id) REFERENCES organizations(organization_id)
);

CREATE TABLE teams (
    team_id TEXT PRIMARY KEY,
    organization_id TEXT,
    name TEXT,
    created_at TIMESTAMP,
    FOREIGN KEY (organization_id) REFERENCES organizations(organization_id)
);

CREATE TABLE team_memberships (
    team_id TEXT,
    user_id TEXT,
    PRIMARY KEY (team_id, user_id),
    FOREIGN KEY (team_id) REFERENCES teams(team_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- =========================
-- PROJECTS & SECTIONS
-- =========================

CREATE TABLE projects (
    project_id TEXT PRIMARY KEY,
    team_id TEXT,
    name TEXT,
    project_type TEXT,
    created_at TIMESTAMP,
    FOREIGN KEY (team_id) REFERENCES teams(team_id)
);

CREATE TABLE sections (
    section_id TEXT PRIMARY KEY,
    project_id TEXT,
    name TEXT,
    position INTEGER,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

-- =========================
-- TASKS
-- =========================

CREATE TABLE tasks (
    task_id TEXT PRIMARY KEY,
    project_id TEXT,
    section_id TEXT,
    assignee_id TEXT,
    name TEXT,
    description TEXT,
    due_date DATE,
    completed BOOLEAN,
    created_at TIMESTAMP,
    completed_at TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(project_id),
    FOREIGN KEY (section_id) REFERENCES sections(section_id),
    FOREIGN KEY (assignee_id) REFERENCES users(user_id)
);

CREATE TABLE subtasks (
    subtask_id TEXT PRIMARY KEY,
    parent_task_id TEXT,
    assignee_id TEXT,
    name TEXT,
    completed BOOLEAN,
    created_at TIMESTAMP,
    completed_at TIMESTAMP,
    FOREIGN KEY (parent_task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (assignee_id) REFERENCES users(user_id)
);

-- =========================
-- COMMENTS
-- =========================

CREATE TABLE comments (
    comment_id TEXT PRIMARY KEY,
    task_id TEXT,
    user_id TEXT,
    content TEXT,
    created_at TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- =========================
-- TAGS & CUSTOM FIELDS
-- =========================

CREATE TABLE tags (
    tag_id TEXT PRIMARY KEY,
    name TEXT
);

CREATE TABLE task_tags (
    task_id TEXT,
    tag_id TEXT,
    PRIMARY KEY (task_id, tag_id),
    FOREIGN KEY (task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (tag_id) REFERENCES tags(tag_id)
);

CREATE TABLE custom_fields (
    field_id TEXT PRIMARY KEY,
    name TEXT,
    field_type TEXT
);

CREATE TABLE custom_field_values (
    field_id TEXT,
    task_id TEXT,
    value TEXT,
    PRIMARY KEY (field_id, task_id),
    FOREIGN KEY (field_id) REFERENCES custom_fields(field_id),
    FOREIGN KEY (task_id) REFERENCES tasks(task_id)
);
