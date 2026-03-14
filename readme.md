# pg-interface-lab

A technical repository demonstrating robust database connectivity and management with PostgreSQL 18.3. This lab focuses on multi-language interaction (Python and C) and proficient schema design for real-world application scenarios.

## Overview

The goal of this project is to explore and implement various methods of accessing and manipulating a PostgreSQL database. It covers the full lifecycle of database interaction, from schema initialization to advanced data filtering and JSONB handling.

## Features

* **Schema Management:** Automated database initialization using SQL scripts.
* **Diverse Data Types:** Implementation of diverse PostgreSQL types including `JSONB`, `NUMERIC`, and `TIMESTAMP`.
* **Python API (psycopg2):** High-level database interaction for CRUD operations and parameterized querying.
* **C API (libpq):** Low-level socket-based connectivity and result-set management using the native PostgreSQL library.
* **Optimization:** Utilization of database indexing to improve query performance on filtered datasets.

## Project Structure

```text
pg-interface-lab/
├── src/
│   ├── python/
│   │   └── db_interaction.py      # Python interaction logic using psycopg2
│   └── c_interactor/
│       └── db_connector.c         # Native C implementation using libpq
├── sql/
│   └── init_schema.sql            # Core database schema and initial data
├── .gitignore                     # Clean repository management
└── README.md                      # Project documentation

```

## Use Case: Company Employee Management

The current implementation utilizes a corporate management system as the primary use case. It simulates:

1. **Onboarding:** Adding employee records with structured and semi-structured (JSONB) skillsets.
2. **Analysis:** Filtering employees based on salary thresholds and department categories.
3. **State Management:** Tracking active/inactive statuses and update timestamps.

## Prerequisites

* **Database:** PostgreSQL 18.3
* **Python Environment:** Python 3.x with `psycopg2`
* **C Environment:** `gcc` compiler and `libpq-dev` library

## Installation & Usage

### 1. Database Setup

Ensure PostgreSQL is running and create a database.

```bash
# Example
createdb pg_lab

```

### 2. Python Setup

Install the required driver:

```bash
pip install psycopg2

```

Run the interaction script:

```bash
python src/python/db_interaction.py

```

### 3. C Compilation

Compile the native interactor using the `lpq` flag:

```bash
gcc src/c_interactor/db_connector.c -o db_connector -I/usr/include/postgresql -lpq
./db_connector

```

## License

This project is for educational and laboratory purposes. Open source licenses apply to the respective drivers used (`psycopg2`, `libpq`).