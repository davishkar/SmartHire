from flask import render_template, redirect, url_for, flash, request, abort, jsonify
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import Job, Category, Application, Employer, Activity, Interview, Conversation
from app.employer import employer
import re


def employer_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'employer':
            abort(403)
        return f(*args, **kwargs)
    return decorated


def _slugify(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


def _log(user_id, action_type, description, target_url=''):
    db.session.add(Activity(user_id=user_id, action_type=action_type,
                            description=description, target_url=target_url))


# ── Dashboard ──────────────────────────────────────────────────────────────────
@employer.route('/dashboard')
@login_required
@employer_required
def dashboard():
    emp = current_user.employer_profile
    jobs = emp.jobs.order_by(Job.created_at.desc()).all()
    total_apps = sum(j.applicant_count for j in jobs)
    open_jobs  = sum(1 for j in jobs if j.status == 'open')
    return render_template('employer/dashboard.html',
                           emp=emp, jobs=jobs,
                           total_apps=total_apps, open_jobs=open_jobs)


# ── Post Job ───────────────────────────────────────────────────────────────────
@employer.route('/post-job', methods=['GET', 'POST'])
@login_required
@employer_required
def post_job():
    categories = Category.query.all()
    if request.method == 'POST':
        emp = current_user.employer_profile
        job = Job(
            employer_id      = emp.id,
            title            = request.form.get('title', '').strip(),
            description      = request.form.get('description', '').strip(),
            location         = request.form.get('location', '').strip(),
            salary           = request.form.get('salary', '').strip(),
            job_type         = request.form.get('job_type', 'Full-time'),
            work_mode        = request.form.get('work_mode', 'Onsite'),
            required_skills  = request.form.get('required_skills', '').strip(),
            experience_range = request.form.get('experience_range', '').strip(),
            status           = 'open'
        )
        for cid in request.form.getlist('categories'):
            cat = Category.query.get(int(cid))
            if cat:
                job.categories.append(cat)
        db.session.add(job)
        db.session.flush()
        _log(current_user.id, 'posted_job',
             f'{emp.company_name} posted: {job.title}',
             url_for('main.job_detail', job_id=job.id))
        db.session.commit()
        flash('Job posted successfully!', 'success')
        return redirect(url_for('employer.dashboard'))
    return render_template('employer/post_job.html', categories=categories)


# ── Applicants ─────────────────────────────────────────────────────────────────
@employer.route('/jobs/<int:job_id>/applicants')
@login_required
@employer_required
def applicants(job_id):
    job = Job.query.get_or_404(job_id)
    if job.employer.user_id != current_user.id:
        abort(403)
    apps = job.applications.all()
    return render_template('employer/applicants.html', job=job, apps=apps)


# ── Update Application Status ──────────────────────────────────────────────────
@employer.route('/applications/<int:app_id>/update', methods=['POST'])
@login_required
@employer_required
def update_application(app_id):
    application = Application.query.get_or_404(app_id)
    if application.job.employer.user_id != current_user.id:
        abort(403)
    new_status = request.form.get('status')
    if new_status in ('pending', 'reviewed', 'accepted', 'rejected'):
        application.status = new_status
        db.session.commit()
        flash(f'Application marked as {new_status}.', 'success')
    return redirect(url_for('employer.applicants', job_id=application.job_id))


# ── Toggle Job Status ──────────────────────────────────────────────────────────
@employer.route('/jobs/<int:job_id>/toggle', methods=['POST'])
@login_required
@employer_required
def toggle_job(job_id):
    job = Job.query.get_or_404(job_id)
    if job.employer.user_id != current_user.id:
        abort(403)
    job.status = 'closed' if job.status == 'open' else 'open'
    db.session.commit()
    flash(f'Job status changed to {job.status}.', 'info')
    return redirect(url_for('employer.dashboard'))


# ── Profile ────────────────────────────────────────────────────────────────────
@employer.route('/profile', methods=['GET', 'POST'])
@login_required
@employer_required
def profile():
    emp = current_user.employer_profile
    if request.method == 'POST':
        emp.company_name    = request.form.get('company_name', emp.company_name).strip()
        emp.company_desc    = request.form.get('company_desc', emp.company_desc)
        emp.website         = request.form.get('website', emp.website)
        emp.location        = request.form.get('location', emp.location)
        emp.industry        = request.form.get('industry', emp.industry)
        emp.logo_url        = request.form.get('logo_url', emp.logo_url)
        emp.total_employees = request.form.get('total_employees', emp.total_employees)
        emp.company_slug    = _slugify(emp.company_name)
        db.session.commit()
        flash('Profile updated!', 'success')
    return render_template('employer/profile.html', emp=emp)


# ── Hiring Pipeline ────────────────────────────────────────────────────────────
@employer.route('/pipeline/<int:job_id>')
@login_required
@employer_required
def pipeline(job_id):
    job = Job.query.get_or_404(job_id)
    if job.employer.user_id != current_user.id:
        abort(403)
    all_apps    = job.applications.all()
    pending     = [a for a in all_apps if a.status == 'pending']
    reviewed    = [a for a in all_apps if a.status == 'reviewed']
    accepted    = [a for a in all_apps if a.status == 'accepted']
    rejected    = [a for a in all_apps if a.status == 'rejected']
    return render_template('employer/pipeline.html',
                           job=job,
                           pending=pending, reviewed=reviewed,
                           accepted=accepted, rejected=rejected)


# ── AJAX: Update Status from Pipeline ─────────────────────────────────────────
@employer.route('/applications/<int:app_id>/status', methods=['POST'])
@login_required
@employer_required
def update_status_ajax(app_id):
    application = Application.query.get_or_404(app_id)
    if application.job.employer.user_id != current_user.id:
        return jsonify({'error': 'Forbidden'}), 403
    new_status = request.json.get('status')
    if new_status in ('pending', 'reviewed', 'accepted', 'rejected'):
        application.status = new_status
        db.session.commit()
        return jsonify({'ok': True, 'status': new_status})
    return jsonify({'error': 'Invalid status'}), 400


# ── Schedule Interview ─────────────────────────────────────────────────────────
@employer.route('/interviews/<int:app_id>/schedule', methods=['GET', 'POST'])
@login_required
@employer_required
def schedule_interview(app_id):
    application = Application.query.get_or_404(app_id)
    if application.job.employer.user_id != current_user.id:
        abort(403)
    from datetime import datetime as dt
    if request.method == 'POST':
        scheduled_at_str = request.form.get('scheduled_at')
        scheduled_at     = dt.strptime(scheduled_at_str, '%Y-%m-%dT%H:%M')
        fmt              = request.form.get('format', 'Online')
        link             = request.form.get('link_or_location', '').strip()
        notes            = request.form.get('notes', '').strip()
        if application.interview:
            iv = application.interview
            iv.scheduled_at     = scheduled_at
            iv.format           = fmt
            iv.link_or_location = link
            iv.notes            = notes
            iv.status           = 'scheduled'
        else:
            from app.models import Interview
            iv = Interview(application_id=app_id, scheduled_at=scheduled_at,
                           format=fmt, link_or_location=link, notes=notes)
            db.session.add(iv)
        # auto-set application to reviewed
        application.status = 'reviewed'
        db.session.commit()
        flash(f'Interview scheduled for {application.seeker.full_name}!', 'success')
        return redirect(url_for('employer.applicants', job_id=application.job_id))
    return render_template('employer/schedule_interview.html', application=application)
