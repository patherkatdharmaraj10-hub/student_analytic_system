# Student Record & Analytics System

A simple **PostgreSQL + Python + Pandas** project to manage and analyze student, course, and enrollment data.



## Tables Overview

* **program** → program_id, program_name, department
* **student** → student_id, name, email, program_id (FK)
* **student_details** → detail_id, student_id, gpa, status
* **course** → course_id, course_name, credits, program_id (FK)
* **course_details** → enrollment_id, student_id, course_id, grade, semester



## Setup Guide

### 1. Install dependencies

pip install -r requirements.txt

### 2. Create database

sql
CREATE DATABASE bids_db;

### 3. Configure `.env`

DB_HOST=localhost
DB_PORT=5432
DB_NAME=bids_db
DB_USER=postgres
DB_PASSWORD=your_password

### 4. Run SQL files

psql -U postgres -d bids_db -f sql/create_tables.sql
psql -U postgres -d bids_db -f sql/insert_data.sql

### 5. Test connection

python scripts/db_connection.py

### 6. Run analysis

jupyter notebook notebooks/analysis.ipynb


## Key Concepts

* **PRIMARY KEY** → unique row identifier
* **FOREIGN KEY** → links tables
* **JOIN** → combine tables
* **GROUP BY** → aggregation
* **ORDER BY** → sorting


## Pandas Basics

* `pd.read_sql()` → load data
* `groupby()` → aggregation
* `sort_values()` → sorting
* `to_sql()` → save results


## Features

* Relational database design
* SQL + Pandas analytics
* Student performance insights
* Ready for BI dashboards


##  Project Structure

sql/            # SQL scripts
scripts/        # DB connection
notebooks/      # analysis
.env            # config
README.md


## Summary

This project shows how to build a **student analytics system** using SQL and Python, useful for dashboards and reporting.


⭐ Star this repo if you find it useful!
