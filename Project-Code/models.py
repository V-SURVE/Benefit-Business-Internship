from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(40), default="admin")  # admin, hr, crm, finance

class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(100))
    qualification = db.Column(db.String(150))
    experience = db.Column(db.String(80))
    status = db.Column(db.String(40), default="Open")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Candidate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120))
    skills = db.Column(db.String(255))
    resume_filename = db.Column(db.String(255))
    status = db.Column(db.String(40), default="Applied")
    job_id = db.Column(db.Integer, db.ForeignKey("job.id"), nullable=False)

class Interview(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    candidate_id = db.Column(db.Integer, db.ForeignKey("candidate.id"), nullable=False)
    scheduled_at = db.Column(db.String(60))
    interviewer = db.Column(db.String(120))
    status = db.Column(db.String(40), default="Scheduled")  # Selected, Rejected, On Hold

class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(150), nullable=False)
    contact_person = db.Column(db.String(120))
    phone = db.Column(db.String(30))
    status = db.Column(db.String(40), default="Active")

class Lead(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("client.id"), nullable=True)
    source = db.Column(db.String(80))
    product_needed = db.Column(db.String(120))
    assigned_executive = db.Column(db.String(120))
    status = db.Column(db.String(40), default="New")
    next_followup_date = db.Column(db.String(30))
    remarks = db.Column(db.Text)

class FinancialApplication(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(30))
    email = db.Column(db.String(120))
    product_category = db.Column(db.String(40), nullable=False)  # Credit Card or Loan
    product_name = db.Column(db.String(120))  # Personal Loan, Vehicle Loan, Card name
    amount_requested = db.Column(db.Float)
    documents_status = db.Column(db.String(60), default="Pending")
    status = db.Column(db.String(50), default="New Enquiry")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)