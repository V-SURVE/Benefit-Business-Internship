CREATE TABLE roles (
    role_id SERIAL PRIMARY KEY,
    role_name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    role_id INTEGER NOT NULL REFERENCES roles(role_id),
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE jobs (
    job_id SERIAL PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    description TEXT,
    qualification VARCHAR(150),
    experience_required VARCHAR(80),
    salary_range VARCHAR(80),
    location VARCHAR(100),
    status VARCHAR(30) DEFAULT 'Open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE candidates (
    candidate_id SERIAL PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(150),
    phone VARCHAR(25),
    qualification VARCHAR(150),
    experience_years NUMERIC(4,1) DEFAULT 0,
    skills TEXT,
    resume_path VARCHAR(255),
    status VARCHAR(30) DEFAULT 'Applied',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE interviews (
    interview_id SERIAL PRIMARY KEY,
    job_id INTEGER NOT NULL REFERENCES jobs(job_id) ON DELETE CASCADE,
    candidate_id INTEGER NOT NULL REFERENCES candidates(candidate_id) ON DELETE CASCADE,
    interviewer_name VARCHAR(120),
    interview_date DATE NOT NULL,
    interview_time TIME NOT NULL,
    status VARCHAR(30) DEFAULT 'Scheduled',
    remarks TEXT
);

CREATE TABLE clients (
    client_id SERIAL PRIMARY KEY,
    company_name VARCHAR(150) NOT NULL,
    contact_person VARCHAR(120),
    email VARCHAR(150),
    phone VARCHAR(25),
    business_requirements TEXT,
    status VARCHAR(30) DEFAULT 'Active'
);

CREATE TABLE leads (
    lead_id SERIAL PRIMARY KEY,
    client_id INTEGER REFERENCES clients(client_id) ON DELETE SET NULL,
    assigned_to INTEGER REFERENCES users(user_id) ON DELETE SET NULL,
    lead_source VARCHAR(80),
    product_required VARCHAR(120),
    status VARCHAR(30) DEFAULT 'New',
    remarks TEXT
);

CREATE TABLE follow_ups (
    followup_id SERIAL PRIMARY KEY,
    lead_id INTEGER NOT NULL REFERENCES leads(lead_id) ON DELETE CASCADE,
    executive_id INTEGER REFERENCES users(user_id) ON DELETE SET NULL,
    followup_date DATE NOT NULL,
    next_followup_date DATE,
    status VARCHAR(30) DEFAULT 'Upcoming',
    remarks TEXT
);

CREATE TABLE credit_card_applications (
    application_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(120) NOT NULL,
    mobile VARCHAR(25) NOT NULL,
    email VARCHAR(150),
    employment_type VARCHAR(60),
    monthly_income NUMERIC(12,2),
    city VARCHAR(80),
    card_product VARCHAR(120),
    status VARCHAR(40) DEFAULT 'New Enquiry'
);

CREATE TABLE loan_applications (
    loan_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(120) NOT NULL,
    mobile VARCHAR(25) NOT NULL,
    email VARCHAR(150),
    employment_type VARCHAR(60),
    monthly_income NUMERIC(12,2),
    loan_type VARCHAR(60) NOT NULL,
    amount_requested NUMERIC(14,2) NOT NULL,
    purpose TEXT,
    city VARCHAR(80),
    status VARCHAR(40) DEFAULT 'New Enquiry'
);

CREATE TABLE documents (
    document_id SERIAL PRIMARY KEY,
    file_name VARCHAR(255) NOT NULL,
    file_type VARCHAR(50),
    storage_path VARCHAR(255) NOT NULL,
    related_module VARCHAR(40) NOT NULL,
    related_id INTEGER NOT NULL,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO roles (role_name) VALUES ('Admin'), ('HR'), ('CRM'), ('Finance');
INSERT INTO jobs (title, location, experience_required, salary_range, status)
VALUES ('Test Data Analyst', 'Mumbai', '0-1 yrs', '3-5 LPA', 'Open');