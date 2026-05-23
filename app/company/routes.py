from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app import db
from app.models import Employer, CompanyFollower, Job, Activity
from app.company import company


def _log_activity(user_id, action_type, description, target_url=''):
    db.session.add(Activity(user_id=user_id, action_type=action_type,
                            description=description, target_url=target_url))


# ── Public Company Page ────────────────────────────────────────────────────────
@company.route('/<slug>')
def company_page(slug):
    emp = Employer.query.filter_by(company_slug=slug).first_or_404()
    jobs = emp.jobs.filter_by(status='open').order_by(Job.created_at.desc()).all()
    is_following = False
    if current_user.is_authenticated:
        is_following = emp.is_followed_by(current_user.id)
    return render_template('company/company_page.html',
                           emp=emp, jobs=jobs, is_following=is_following)


# ── Follow / Unfollow ─────────────────────────────────────────────────────────
@company.route('/<slug>/follow', methods=['POST'])
@login_required
def toggle_follow(slug):
    emp = Employer.query.filter_by(company_slug=slug).first_or_404()
    existing = emp.followers.filter_by(user_id=current_user.id).first()
    if existing:
        db.session.delete(existing)
        flash(f'Unfollowed {emp.company_name}.', 'info')
    else:
        db.session.add(CompanyFollower(user_id=current_user.id, employer_id=emp.id))
        _log_activity(current_user.id, 'followed',
                      f'Started following {emp.company_name}',
                      url_for('company.company_page', slug=slug))
        flash(f'Now following {emp.company_name}!', 'success')
    db.session.commit()
    return redirect(url_for('company.company_page', slug=slug))
