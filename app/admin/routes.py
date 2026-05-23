from flask import render_template, redirect, url_for, flash, request, abort, jsonify
from flask_login import login_required, current_user
from functools import wraps
from datetime import datetime, timedelta
from sqlalchemy import func
from app import db
from app.models import User, Job, Application, JobSeeker, Employer, Category, Activity
from app.admin import admin


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            abort(403)
        return f(*args, **kwargs)
    return decorated


@admin.route('/dashboard')
@login_required
@admin_required
def dashboard():
    total_users     = User.query.count()
    total_jobs      = Job.query.count()
    open_jobs       = Job.query.filter_by(status='open').count()
    total_apps      = Application.query.count()
    total_seekers   = JobSeeker.query.count()
    total_employers = Employer.query.count()
    recent_apps     = Application.query.order_by(Application.applied_at.desc()).limit(10).all()
    recent_jobs     = Job.query.order_by(Job.created_at.desc()).limit(8).all()
    return render_template('admin/dashboard.html',
                           total_users=total_users, total_jobs=total_jobs,
                           open_jobs=open_jobs, total_apps=total_apps,
                           total_seekers=total_seekers, total_employers=total_employers,
                           recent_apps=recent_apps, recent_jobs=recent_jobs)


@admin.route('/users')
@login_required
@admin_required
def users():
    all_users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin/users.html', users=all_users)


@admin.route('/jobs')
@login_required
@admin_required
def jobs():
    all_jobs = Job.query.order_by(Job.created_at.desc()).all()
    return render_template('admin/jobs.html', jobs=all_jobs)


@admin.route('/applications')
@login_required
@admin_required
def applications():
    all_apps = Application.query.order_by(Application.applied_at.desc()).all()
    return render_template('admin/applications.html', apps=all_apps)


@admin.route('/users/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == 'admin':
        flash('Cannot delete admin accounts.', 'danger')
        return redirect(url_for('admin.users'))
    db.session.delete(user)
    db.session.commit()
    flash('User deleted.', 'success')
    return redirect(url_for('admin.users'))


@admin.route('/users/<int:user_id>/verify', methods=['POST'])
@login_required
@admin_required
def toggle_verify_user(user_id):
    user = User.query.get_or_404(user_id)
    user.is_verified = not user.is_verified
    # Propagate to employer profile too
    if user.employer_profile:
        user.employer_profile.is_verified = user.is_verified
    db.session.commit()
    state = 'verified ✔' if user.is_verified else 'unverified'
    flash(f'{user.email} marked as {state}.', 'success')
    return redirect(url_for('admin.users'))


@admin.route('/jobs/<int:job_id>/remove', methods=['POST'])
@login_required
@admin_required
def remove_job(job_id):
    job = Job.query.get_or_404(job_id)
    db.session.delete(job)
    db.session.commit()
    flash('Job removed.', 'success')
    return redirect(url_for('admin.jobs'))


@admin.route('/categories', methods=['GET', 'POST'])
@login_required
@admin_required
def categories():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        if name and not Category.query.filter_by(name=name).first():
            db.session.add(Category(name=name))
            db.session.commit()
            flash(f'Category "{name}" added.', 'success')
        else:
            flash('Category already exists or name is empty.', 'warning')
    cats = Category.query.order_by(Category.name).all()
    return render_template('admin/categories.html', categories=cats)


# ── Analytics Dashboard ────────────────────────────────────────────────────────
@admin.route('/analytics')
@login_required
@admin_required
def analytics():
    return render_template('admin/analytics.html')


@admin.route('/analytics/data')
@login_required
@admin_required
def analytics_data():
    # Monthly new users (last 6 months)
    months_labels = []
    user_counts   = []
    app_counts    = []
    for i in range(5, -1, -1):
        dt    = datetime.utcnow() - timedelta(days=30 * i)
        label = dt.strftime('%b %Y')
        months_labels.append(label)
        start = dt.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        if i > 0:
            end_dt = datetime.utcnow() - timedelta(days=30 * (i - 1))
            end = end_dt.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        else:
            end = datetime.utcnow()
        user_counts.append(User.query.filter(
            User.created_at >= start, User.created_at < end).count())
        app_counts.append(Application.query.filter(
            Application.applied_at >= start, Application.applied_at < end).count())

    # Jobs per category
    cat_data = []
    for cat in Category.query.all():
        count = len(cat.jobs)
        if count > 0:
            cat_data.append({'label': cat.name, 'count': count})
    cat_data.sort(key=lambda x: x['count'], reverse=True)

    # Top 5 companies by applicant count
    employers = Employer.query.all()
    emp_data = sorted(
        [{'name': e.company_name, 'count': sum(j.applicant_count for j in e.jobs)}
         for e in employers],
        key=lambda x: x['count'], reverse=True
    )[:5]

    return jsonify({
        'months': months_labels,
        'users':  user_counts,
        'apps':   app_counts,
        'categories': {'labels': [d['label'] for d in cat_data],
                       'data':   [d['count'] for d in cat_data]},
        'top_companies': {'labels': [d['name'] for d in emp_data],
                          'data':   [d['count'] for d in emp_data]},
    })
