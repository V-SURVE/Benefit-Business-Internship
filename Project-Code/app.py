import os
import uuid
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, send_from_directory
)
from werkzeug.utils import secure_filename
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)


def get_db():
    if not app.config["DATABASE_URL"]:
        raise RuntimeError("DATABASE_URL is not set in .env")
    return psycopg2.connect(app.config["DATABASE_URL"], cursor_factory=RealDictCursor)


def allowed_resume(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in app.config["ALLOWED_RESUME_EXTENSIONS"]


@app.route("/")
def home():
    return redirect(url_for("recruitment_dashboard"))


@app.route("/recruitment/dashboard")
def recruitment_dashboard():
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) AS cnt FROM jobs")
        total_jobs = cur.fetchone()["cnt"]

        cur.execute("SELECT COUNT(*) AS cnt FROM candidates")
        total_candidates = cur.fetchone()["cnt"]

        cur.execute("SELECT COUNT(*) AS cnt FROM interviews WHERE status = 'Scheduled'")
        interviews_scheduled = cur.fetchone()["cnt"]

        cur.execute("SELECT COUNT(*) AS cnt FROM interviews WHERE status = 'Selected'")
        selected_candidates = cur.fetchone()["cnt"]

        cur.execute("SELECT COUNT(*) AS cnt FROM candidates WHERE status = 'Applied'")
        pending_applications = cur.fetchone()["cnt"]

        cur.execute("""
            SELECT i.interview_id, i.interview_date, i.interview_time, i.interviewer_name, i.status,
                   c.full_name AS candidate_name, j.title AS job_title
            FROM interviews i
            JOIN candidates c ON i.candidate_id = c.candidate_id
            JOIN jobs j ON i.job_id = j.job_id
            ORDER BY i.interview_date DESC, i.interview_time DESC
            LIMIT 8
        """)
        recent_interviews = cur.fetchall()
    finally:
        conn.close()

    stats = {
        "total_jobs": total_jobs,
        "total_candidates": total_candidates,
        "interviews_scheduled": interviews_scheduled,
        "selected_candidates": selected_candidates,
        "pending_applications": pending_applications,
    }
    return render_template("recruitment_dashboard.html", stats=stats, recent_interviews=recent_interviews)


# ---------------- JOB MANAGEMENT ----------------
@app.route("/recruitment/jobs", methods=["GET", "POST"])
def jobs_page():
    conn = get_db()
    try:
        cur = conn.cursor()
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            qualification = request.form.get("qualification", "").strip()
            experience = request.form.get("experience_required", "").strip()
            salary = request.form.get("salary_range", "").strip()
            location = request.form.get("location", "").strip()
            status = request.form.get("status", "Open").strip()

            if not title or not location:
                flash("Job title and location are required.", "error")
            else:
                cur.execute("""
                    INSERT INTO jobs (title, description, qualification, experience_required, salary_range, location, status)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (title, description, qualification, experience, salary, location, status))
                conn.commit()
                flash("Job vacancy added.", "success")
            return redirect(url_for("jobs_page"))

        cur.execute("SELECT * FROM jobs ORDER BY job_id DESC")
        jobs = cur.fetchall()
    finally:
        conn.close()
    return render_template("jobs.html", jobs=jobs)


@app.route("/recruitment/jobs/<int:job_id>/status", methods=["POST"])
def update_job_status(job_id):
    status = request.form.get("status", "Open")
    if status not in {"Open", "On Hold", "Closed", "Filled"}:
        status = "Open"
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("UPDATE jobs SET status = %s WHERE job_id = %s", (status, job_id))
        conn.commit()
        flash("Job status updated.", "success")
    finally:
        conn.close()
    return redirect(url_for("jobs_page"))


@app.route("/recruitment/jobs/<int:job_id>/edit", methods=["POST"])
def edit_job(job_id):
    title = request.form.get("title", "").strip()
    location = request.form.get("location", "").strip()
    qualification = request.form.get("qualification", "").strip()
    experience = request.form.get("experience_required", "").strip()
    salary = request.form.get("salary_range", "").strip()
    description = request.form.get("description", "").strip()
    status = request.form.get("status", "Open").strip()

    if not title or not location:
        flash("Title and location cannot be empty.", "error")
        return redirect(url_for("jobs_page"))

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("""
            UPDATE jobs
            SET title = %s, location = %s, qualification = %s, experience_required = %s,
                salary_range = %s, description = %s, status = %s
            WHERE job_id = %s
        """, (title, location, qualification, experience, salary, description, status, job_id))
        conn.commit()
        flash("Job details updated.", "success")
    finally:
        conn.close()
    return redirect(url_for("jobs_page"))


# ---------------- CANDIDATE MANAGEMENT ----------------
@app.route("/recruitment/candidates", methods=["GET", "POST"])
def candidates_page():
    conn = get_db()
    try:
        cur = conn.cursor()
        if request.method == "POST":
            full_name = request.form.get("full_name", "").strip()
            email = request.form.get("email", "").strip()
            phone = request.form.get("phone", "").strip()
            qualification = request.form.get("qualification", "").strip()
            exp_raw = request.form.get("experience_years", "0").strip()
            skills = request.form.get("skills", "").strip()
            resume_file = request.files.get("resume")

            try:
                experience_years = max(0.0, float(exp_raw or 0))
            except ValueError:
                flash("Experience must be a valid number.", "error")
                return redirect(url_for("candidates_page"))

            if not full_name:
                flash("Candidate full name is required.", "error")
                return redirect(url_for("candidates_page"))

            resume_rel_path = None
            if resume_file and resume_file.filename:
                if not allowed_resume(resume_file.filename):
                    flash("Only PDF, DOC, or DOCX resumes are allowed.", "error")
                    return redirect(url_for("candidates_page"))
                safe_name = secure_filename(resume_file.filename)
                stored_name = f"{uuid.uuid4().hex[:8]}_{safe_name}"
                save_path = os.path.join(app.config["UPLOAD_FOLDER"], stored_name)
                resume_file.save(save_path)
                resume_rel_path = stored_name

            cur.execute("""
                INSERT INTO candidates
                    (full_name, email, phone, qualification, experience_years, skills, resume_path, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, 'Applied')
                RETURNING candidate_id
            """, (full_name, email, phone, qualification, experience_years, skills, resume_rel_path))
            new_id = cur.fetchone()["candidate_id"]

            if resume_rel_path:
                cur.execute("""
                    INSERT INTO documents (file_name, file_type, storage_path, related_module, related_id)
                    VALUES (%s, %s, %s, 'recruitment', %s)
                """, (resume_file.filename, resume_rel_path.rsplit(".", 1)[1].lower(), resume_rel_path, new_id))

            conn.commit()
            flash("Candidate registered successfully.", "success")
            return redirect(url_for("candidates_page"))

        q_skill = request.args.get("skill", "").strip()
        q_qual = request.args.get("qualification", "").strip()
        q_exp = request.args.get("min_exp", "").strip()

        sql = "SELECT * FROM candidates WHERE 1=1"
        params = []
        if q_skill:
            sql += " AND (skills ILIKE %s OR full_name ILIKE %s)"
            params.extend([f"%{q_skill}%", f"%{q_skill}%"])
        if q_qual:
            sql += " AND qualification ILIKE %s"
            params.append(f"%{q_qual}%")
        if q_exp:
            try:
                min_exp_val = float(q_exp)
                sql += " AND experience_years >= %s"
                params.append(min_exp_val)
            except ValueError:
                pass
        sql += " ORDER BY candidate_id DESC"
        cur.execute(sql, params)
        candidates = cur.fetchall()
    finally:
        conn.close()

    return render_template(
        "candidates.html",
        candidates=candidates,
        filters={"skill": q_skill, "qualification": q_qual, "min_exp": q_exp},
    )


@app.route("/recruitment/candidates/<int:candidate_id>")
def candidate_detail(candidate_id):
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM candidates WHERE candidate_id = %s", (candidate_id,))
        candidate = cur.fetchone()
        if not candidate:
            flash("Candidate not found.", "error")
            return redirect(url_for("candidates_page"))

        cur.execute("""
            SELECT i.*, j.title AS job_title, j.location AS job_location
            FROM interviews i
            JOIN jobs j ON i.job_id = j.job_id
            WHERE i.candidate_id = %s
            ORDER BY i.interview_date DESC, i.interview_time DESC
        """, (candidate_id,))
        interviews = cur.fetchall()
    finally:
        conn.close()
    return render_template("candidate_detail.html", candidate=candidate, interviews=interviews)

@app.route("/recruitment/candidates/<int:candidate_id>/delete", methods=["POST"])
def delete_candidate(candidate_id):
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("SELECT resume_path FROM candidates WHERE candidate_id = %s", (candidate_id,))
        row = cur.fetchone()
        if not row:
            flash("Candidate not found.", "error")
            return redirect(url_for("candidates_page"))

        cur.execute("DELETE FROM interviews WHERE candidate_id = %s", (candidate_id,))
        cur.execute(
            "DELETE FROM documents WHERE related_module = 'recruitment' AND related_id = %s",
            (candidate_id,),
        )
        cur.execute("DELETE FROM candidates WHERE candidate_id = %s", (candidate_id,))
        conn.commit()

        if row["resume_path"]:
            resume_file = os.path.join(app.config["UPLOAD_FOLDER"], os.path.basename(row["resume_path"]))
            if os.path.isfile(resume_file):
                os.remove(resume_file)

        flash("Candidate deleted.", "success")
    finally:
        conn.close()
    return redirect(url_for("candidates_page"))

@app.route("/recruitment/resumes/<path:filename>")
def download_resume(filename):
    safe = os.path.basename(filename)
    return send_from_directory(app.config["UPLOAD_FOLDER"], safe, as_attachment=False)


# ---------------- INTERVIEW MANAGEMENT ----------------
@app.route("/recruitment/interviews", methods=["GET", "POST"])
def interviews_page():
    conn = get_db()
    try:
        cur = conn.cursor()
        if request.method == "POST":
            job_id = request.form.get("job_id")
            candidate_id = request.form.get("candidate_id")
            interviewer = request.form.get("interviewer_name", "").strip()
            interview_date = request.form.get("interview_date", "").strip()
            interview_time = request.form.get("interview_time", "").strip()
            remarks = request.form.get("remarks", "").strip()

            if not (job_id and candidate_id and interview_date and interview_time):
                flash("Job, candidate, date, and time are required.", "error")
            else:
                cur.execute("""
                    INSERT INTO interviews
                        (job_id, candidate_id, interviewer_name, interview_date, interview_time, status, remarks)
                    VALUES (%s, %s, %s, %s, %s, 'Scheduled', %s)
                """, (job_id, candidate_id, interviewer, interview_date, interview_time, remarks))
                cur.execute("UPDATE candidates SET status = 'Interview Scheduled' WHERE candidate_id = %s", (candidate_id,))
                conn.commit()
                flash("Interview scheduled.", "success")
            return redirect(url_for("interviews_page"))

        cur.execute("SELECT job_id, title, status FROM jobs ORDER BY title")
        jobs = cur.fetchall()

        cur.execute("SELECT candidate_id, full_name FROM candidates ORDER BY full_name")
        candidates = cur.fetchall()

        cur.execute("""
            SELECT i.*, c.full_name AS candidate_name, j.title AS job_title
            FROM interviews i
            JOIN candidates c ON i.candidate_id = c.candidate_id
            JOIN jobs j ON i.job_id = j.job_id
            ORDER BY i.interview_date DESC, i.interview_time DESC
        """)
        interviews = cur.fetchall()
    finally:
        conn.close()

    return render_template("interviews.html", jobs=jobs, candidates=candidates, interviews=interviews)


@app.route("/recruitment/interviews/<int:interview_id>/outcome", methods=["POST"])
def update_interview_outcome(interview_id):
    outcome = request.form.get("status", "On Hold")
    if outcome not in {"Scheduled", "Selected", "Rejected", "On Hold"}:
        outcome = "On Hold"

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("""
            UPDATE interviews SET status = %s WHERE interview_id = %s
            RETURNING candidate_id
        """, (outcome, interview_id))
        row = cur.fetchone()
        if row and outcome in {"Selected", "Rejected"}:
            cand_status = "Selected" if outcome == "Selected" else "Rejected"
            cur.execute("UPDATE candidates SET status = %s WHERE candidate_id = %s", (cand_status, row["candidate_id"]))
        conn.commit()
        flash(f"Interview marked as {outcome}.", "success")
    finally:
        conn.close()
    return redirect(url_for("interviews_page"))


if __name__ == "__main__":
    app.run(debug=True)