import csv
import io
from flask import Response, abort, request
from flask_login import login_required, current_user
from app.models import Application, Job, User
from app.reports import reports


def _csv_response(filename, headers, rows):
    """Helper: create a streaming CSV download response."""
    def generate():
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(headers)
        yield buf.getvalue()
        for row in rows:
            buf = io.StringIO()
            writer = csv.writer(buf)
            writer.writerow(row)
            yield buf.getvalue()

    return Response(
        generate(),
        mimetype='text/csv',
        headers={'Content-Disposition': f'attachment;filename={filename}'}
    )


# ─── Admin: All Applications ──────────────────────────────────────────────────
@reports.route('/applications')
@login_required
def all_applications():
    if current_user.role not in ('admin', 'employer'):
        abort(403)

    apps = Application.query.all()
    headers = ['Applicant Name', 'Applicant Email', 'Job Title',
               'Company', 'Status', 'Applied Date']
    rows = [
        [
            app.seeker.full_name,
            app.seeker.user.email,
            app.job.title,
            app.job.employer.company_name,
            app.status,
            app.applied_at.strftime('%Y-%m-%d %H:%M')
        ]
        for app in apps
    ]
    return _csv_response('applications_report.csv', headers, rows)


# ─── Admin: All Jobs ──────────────────────────────────────────────────────────
@reports.route('/jobs')
@login_required
def all_jobs():
    if current_user.role != 'admin':
        abort(403)

    jobs = Job.query.all()
    headers = ['Job Title', 'Company', 'Location', 'Job Type',
               'Salary', 'Status', 'Total Applicants', 'Posted Date']
    rows = [
        [
            job.title,
            job.employer.company_name,
            job.location,
            job.job_type,
            job.salary,
            job.status,
            job.applicant_count,
            job.created_at.strftime('%Y-%m-%d')
        ]
        for job in jobs
    ]
    return _csv_response('jobs_report.csv', headers, rows)


# ─── Admin: All Users ─────────────────────────────────────────────────────────
@reports.route('/users')
@login_required
def all_users():
    if current_user.role != 'admin':
        abort(403)

    users = User.query.all()
    headers = ['ID', 'Email', 'Role', 'Registered Date']
    rows = [
        [u.id, u.email, u.role, u.created_at.strftime('%Y-%m-%d')]
        for u in users
    ]
    return _csv_response('users_report.csv', headers, rows)


# ─── Employer: Applicants for a specific job ──────────────────────────────────
@reports.route('/jobs/<int:job_id>/applicants')
@login_required
def job_applicants(job_id):
    if current_user.role not in ('admin', 'employer'):
        abort(403)

    job = Job.query.get_or_404(job_id)

    # Employers can only export their own jobs
    if current_user.role == 'employer':
        if job.employer.user_id != current_user.id:
            abort(403)

    apps = job.applications.all()
    headers = ['Applicant Name', 'Email', 'Skills', 'Location',
               'Status', 'Cover Letter', 'Applied Date']
    rows = [
        [
            app.seeker.full_name,
            app.seeker.user.email,
            app.seeker.skills or '',
            app.seeker.location or '',
            app.status,
            (app.cover_letter or '')[:200],
            app.applied_at.strftime('%Y-%m-%d %H:%M')
        ]
        for app in apps
    ]
    filename = f'applicants_{job.title.replace(" ", "_")}.csv'
    return _csv_response(filename, headers, rows)
