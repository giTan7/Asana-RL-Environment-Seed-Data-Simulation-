# Asana RL Environment (Seed Data Simulation)

## Overview

This repository contains a Python-based pipeline to generate realistic seed data for an **Asana-like project management environment**. The data can be used to simulate enterprise workflows, enabling reinforcement learning models or testing automation tools in a controlled, realistic setting.

The simulation models a B2B SaaS organization with realistic **users, teams, projects, sections, tasks, subtasks, comments, tags, and custom fields**, simulating a medium-to-large enterprise with **5,000 users, 50 teams, and 150 projects** along with their associated workflows.

---

## Features

* Generates a **SQLite database** (`asana_simulation.sqlite`) with fully connected tables
* Realistic user and team structures with **many-to-many memberships**
* Projects divided into **sections and tasks** with **parent-child subtasks**
* Task metadata includes **assignees, due dates, completion status, tags, comments, and custom fields**
* Data generated using **Faker**, curated templates, and simple heuristics for realistic distributions
* Supports configurable number of **users, projects, and tasks**

---

## Installation

Clone the repository:

```bash
git clone <repo-url>
cd asana_seed_sim
```

Create a virtual environment and install dependencies:

```bash
python -m venv venv
# Activate the environment
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux/macOS
pip install -r requirements.txt
```

---

## Usage

Run the main script to generate the SQLite database:

```bash
python src/main.py
```

The generated database will be available at:

```
output/asana_simulation.sqlite
```

You can adjust the configuration (number of users, projects, tasks) in the `.env` or `config` file as needed.

---

## Directory Structure

```
asana_seed_sim/
├── README.md
├── requirements.txt
├── schema.sql
├── .env.example
├── src/
│   ├── main.py
│   ├── generators/       # Data generation logic
│   └── utils/            # Helper functions
└── output/
    └── asana_simulation.sqlite
```

---

## Notes

* **Temporal consistency** and **referential integrity** are maintained across all tables
* **Subtasks** are linked using a **parent task reference**
* Only a subset of tasks have **comments, tags, and custom field values** to simulate realistic variation
