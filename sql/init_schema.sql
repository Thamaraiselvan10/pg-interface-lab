-- USE CASE: Company Employee Management System
-- PURPOSE: Practice PostgreSQL table creation with diverse data types (JSONB, Numeric, Boolean).

-- Create a table for managing corporate employee records
CREATE TABLE IF NOT EXISTS employees (
    emp_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(50),
    job_title VARCHAR(50),
    salary NUMERIC(12, 2),
    is_active BOOLEAN DEFAULT TRUE,
    skills JSONB, -- Storing semi-structured data like technical proficiencies
    performance_score FLOAT,
    join_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_update TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Adding an index to practice performance optimization for filtering
CREATE INDEX IF NOT EXISTS idx_dept_salary ON employees (department, salary);

-- Initial data for testing basic insertions
INSERT INTO employees (name, department, job_title, salary, skills)
VALUES 
('Thamaraiselvan S', 'IT', 'Security Analyst', 95000.00, '{"primary": "Python", "secondary": "PostgreSQL"}'),
('Supreethaa S', 'Engineering', 'Developer', 92000.00, '{"primary": "C", "secondary": "Linux"}')
ON CONFLICT DO NOTHING;   