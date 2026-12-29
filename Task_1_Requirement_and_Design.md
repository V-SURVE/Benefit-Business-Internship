# Task 1: Requirement Analysis, Project Planning & System Design
**Organization:** Benefit Business Solutions Pvt. Ltd.  
**Project:** Integrated Business Management System (Recruitment, CRM & Financial Services)

# 1. Problem Statement
Benefit Business Solutions Pvt. Ltd. handles recruitment, customer enquiries, business leads, follow-ups, and financial-service applications across separate notes and spreadsheets. Manual tracking creates gaps in maintaining candidate/client records, scheduling interviews, tracking follow-ups, managing documents, generating reports, and monitoring business performance. A centralized web platform is required to unify records, workflows, and reporting.

# 2. Project Objective
Build one centralized web-based management system covering:
1. Recruitment Management
2. Business / CRM Management
3. Financial Services Application Management
supported by a centralized Admin Panel and integrated dashboard.

# 3. Module 1: Recruitment Management & Dashboard
- **Job Management:** Job vacancy, description, qualification, experience, salary range, location, status.
- **Candidate Management:** Registration, personal details, qualification, experience, skills, resume upload, search & filter.
- **Interview Management:** Scheduling, date/time, interviewer details, status (`Selected`, `Rejected`, `On Hold`).
- **Relationships:** `Job` (1) > (N) `Candidate` > (N) `Interview`.
- **Dashboard Metrics:** Total Jobs, Total Candidates, Interviews Scheduled, Selected Candidates, Pending Applications.

# 4. Module 2: Business / CRM Management, Follow-ups & Dashboard
- **Client Management:** Registration, company details, contact person, contact info, business requirements, client status.
- **Lead Management:** New lead, lead source, product/service required, lead status, assigned executive, follow-up date, remarks.
- **Follow-ups:** Upcoming, Completed, Pending, Next Follow-up Date.
  - **Flow:** `New Lead` -> `Assigned & Follow-up Scheduled` -> `Follow-up Completed / Remarks Logged` -> `Next Follow-up` or `Converted / Closed`.
- **Dashboard Metrics:** Total Leads, Active Leads, Converted Leads, Pending Follow-ups, Client Statistics.

## 5. Module 3: Financial Services, Lifecycle & Boundary
- **Credit Card Enquiry / Application:** Name, mobile, email, employment type, monthly income, city, required card/product, required documents. Statuses: `New`, `Documents Pending`, `Submitted`, `Under Process`, `Approved`, `Rejected`, `Closed`.
- **Loan Enquiry / Application:** Personal Loan, Business Loan, Vehicle Loan, and other applicable products. Fields: name, contact details, employment/business type, income info, loan amount requested, purpose, city, required documents.
- **Loan Lifecycle:** `New Enquiry` -> `Documents Pending` -> `Application Submitted` -> `Under Process` -> `Approved / Rejected` -> `Closed`.
- **Boundary:** Tracks enquiries, applications, documents, and statuses only. Eligibility assessment, KYC verification, credit decisions, and official approvals remain with the bank, NBFC, financial institution, and applicable regulations.

## 6. Admin Panel & Integrated Dashboard
- **Admin Areas:** Candidates, Jobs, Clients, Leads, Financial Applications, Follow-ups, Documents, Users, Reports.
- **Integrated Dashboard Categories:**
  - Recruitment: Jobs & Candidates
  - Interviews: Scheduled & Completed
  - CRM: Leads & Clients
  - Follow-ups: Pending & Completed
  - Finance: Loan Applications & Credit Card Applications
  - Reports: Business/Application Statistics

## 7. Optional Scope (Not Mandatory Core MVP)
>  **Customer Portal:** Register/login, submit financial enquiries/applications, upload documents, check status/updates.
> **Advanced Features:** Role-based login, REST APIs, email/SMS/WhatsApp alerts, automated reminders, advanced search/filters, analytics dashboard, resume parsing, AI job-candidate matching, document management, ATS, Excel/PDF export.

## 8. Core Workflows & Module Map
>  **Recruitment Flow:** `Candidate` -> `Job` -> `Interview` -> `Selection`
> **CRM Flow:** `Lead` -> `Follow-up` -> `Client Conversion`
> **Financial Services Flow:** `Customer Enquiry` -> `Application` -> `Document Verification` -> `Application Status`
> **Module Map:**
  > Recruitment (`Jobs`, `Candidates`, `Interviews`, `Recruitment Dashboard`)
  > CRM (`Clients`, `Leads`, `Follow-ups`, `CRM Dashboard`)
  >  Financial Services (`Credit Card Enquiries/Applications`, `Loan Enquiries/Applications`, `Documents`, `Application Tracking`)
  > Admin Panel (`Centralized Management`, `Integrated Dashboard / Reports`)

## 9. Technology Stack, Architecture & Security
> **Selected Stack:** HTML, CSS, Bootstrap, JavaScript (light), Python (Flask), PostgreSQL; Tools: VS Code, Git/GitHub, Postman.
> **Architecture:** `Users` -> `Frontend Web Application` -> `Backend / Application Layer (Flask)` -> `Database (PostgreSQL)` -> `Documents / Business Records`.
>  **Privacy & Security:** Dummy/test data only (no real confidential customer, financial, or KYC data); secure authentication, password protection, role-based access, input validation, secure document handling, database access controls.

## 10. 8-Week Plan

> Week 1: Requirement Analysis & Planning
> Week 2: UI/UX & Database Design
> Weeks 3-5: Application Development
> Week 6: Integration & Testing
> Week 7: Bug Fixing & Improvements
> Week 8: Deployment, Documentation & Final Presentation








## 11. Requirement Traceability Checklist

Module
Requirement
Planned Screen / Function
Implementation Status
Testing Status
Recruitment
Add Job Vacancy
Job Form
Planned
Not Started
Recruitment
Candidate Registration
Candidate Form & Resume Upload
Planned
Not Started
Recruitment
Interview Scheduling
Interview Scheduler
Planned
Not Started
CRM
Add Client & Lead
Client / Lead Forms
Planned
Not Started
CRM
Follow-up Tracking
Follow-up Module
Planned
Not Started
Finance
Credit Card Application
Credit Card Form
Planned
Not Started
Finance
Loan Tracking
Loan Form & Status Tracker
Planned
Not Started
Admin
Centralized Control & Reports
Admin Panel & Dashboard
Planned
Not Started

