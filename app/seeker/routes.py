from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import Job, Application, JobSeeker, Activity, Interview
from app.seeker import seeker
import re


def seeker_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'seeker':
            abort(403)
        return f(*args, **kwargs)
    return decorated


def _log(user_id, action_type, description, target_url=''):
    db.session.add(Activity(user_id=user_id, action_type=action_type,
                            description=description, target_url=target_url))


def _auto_username(full_name, user_id):
    base = re.sub(r'[^a-z0-9]+', '', full_name.lower().replace(' ', ''))
    candidate = base or f'user{user_id}'
    if not JobSeeker.query.filter_by(username=candidate).first():
        return candidate
    return f'{candidate}{user_id}'


@seeker.route('/dashboard')
@login_required
@seeker_required
def dashboard():
    sk   = current_user.seeker_profile
    apps = sk.applications.order_by(Application.applied_at.desc()).all()
    return render_template('seeker/dashboard.html', sk=sk, apps=apps)


@seeker.route('/profile', methods=['GET', 'POST'])
@login_required
@seeker_required
def profile():
    sk = current_user.seeker_profile
    if request.method == 'POST':
        sk.full_name       = request.form.get('full_name', sk.full_name).strip()
        sk.headline        = request.form.get('headline', sk.headline)
        sk.about           = request.form.get('about', sk.about)
        sk.photo_url       = request.form.get('photo_url', sk.photo_url)
        sk.skills          = request.form.get('skills', sk.skills)
        sk.resume_text     = request.form.get('resume_text', sk.resume_text)
        sk.location        = request.form.get('location', sk.location)
        sk.phone           = request.form.get('phone', sk.phone)
        sk.experience_json = request.form.get('experience_json', sk.experience_json)
        sk.education_json  = request.form.get('education_json', sk.education_json)
        if not sk.username:
            sk.username = _auto_username(sk.full_name, current_user.id)
        db.session.commit()
        flash('Profile updated!', 'success')
    return render_template('seeker/profile.html', sk=sk)


@seeker.route('/apply/<int:job_id>', methods=['GET', 'POST'])
@login_required
@seeker_required
def apply(job_id):
    job = Job.query.get_or_404(job_id)
    # BUG-001 FIX: prevent applying to closed jobs
    if job.status != 'open':
        flash('This job is no longer accepting applications.', 'warning')
        return redirect(url_for('main.job_detail', job_id=job_id))
    sk  = current_user.seeker_profile
    existing = Application.query.filter_by(job_id=job_id, seeker_id=sk.id).first()
    if existing:
        flash('You have already applied for this job.', 'warning')
        return redirect(url_for('main.job_detail', job_id=job_id))
    if request.method == 'POST':
        app = Application(job_id=job_id, seeker_id=sk.id,
                          cover_letter=request.form.get('cover_letter', ''),
                          status='pending')
        db.session.add(app)
        _log(current_user.id, 'applied',
             f'{sk.full_name} applied to {job.title} at {job.employer.company_name}',
             url_for('main.job_detail', job_id=job.id))
        db.session.commit()
        flash('Application submitted successfully!', 'success')
        return redirect(url_for('seeker.dashboard'))
    return render_template('seeker/apply.html', job=job)


@seeker.route('/applications')
@login_required
@seeker_required
def applications():
    sk   = current_user.seeker_profile
    apps = sk.applications.order_by(Application.applied_at.desc()).all()
    return render_template('seeker/applications.html', apps=apps, sk=sk)


@seeker.route('/connections')
@login_required
@seeker_required
def connections():
    return redirect(url_for('profile.connections'))


@seeker.route('/interviews')
@login_required
@seeker_required
def interviews():
    sk   = current_user.seeker_profile
    apps = sk.applications.all()
    # Filter those with a scheduled interview
    scheduled = [a for a in apps if a.interview and a.interview.status == 'scheduled']
    done      = [a for a in apps if a.interview and a.interview.status == 'done']
    return render_template('seeker/interviews.html', scheduled=scheduled, done=done)
