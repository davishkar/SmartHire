from flask import render_template, request
from app.models import Job, Category, Activity
from app.main import main


@main.route('/')
def index():
    featured_jobs     = Job.query.filter_by(status='open').order_by(Job.created_at.desc()).limit(6).all()
    categories        = Category.query.all()
    total_jobs        = Job.query.filter_by(status='open').count()
    recent_activities = Activity.query.order_by(Activity.created_at.desc()).limit(20).all()
    return render_template('main/index.html',
                           featured_jobs=featured_jobs,
                           categories=categories,
                           total_jobs=total_jobs,
                           recent_activities=recent_activities)


@main.route('/jobs')
def jobs():
    # ── Filter params ──────────────────────────────────────────────────────
    q           = request.args.get('q', '').strip()
    location    = request.args.get('location', '').strip()
    category_id = request.args.get('category', type=int)
    job_type    = request.args.get('job_type', '').strip()
    work_mode   = request.args.get('work_mode', '').strip()
    experience  = request.args.get('experience', '').strip()

    query = Job.query.filter_by(status='open')

    if q:
        query = query.filter(Job.title.ilike(f'%{q}%') | Job.description.ilike(f'%{q}%'))
    if location:
        query = query.filter(Job.location.ilike(f'%{location}%'))
    if category_id:
        query = query.filter(Job.categories.any(id=category_id))
    if job_type:
        query = query.filter_by(job_type=job_type)
    if work_mode:
        query = query.filter_by(work_mode=work_mode)
    if experience:
        query = query.filter_by(experience_range=experience)

    # ── Pagination ─────────────────────────────────────────────────────────
    page     = request.args.get('page', 1, type=int)
    per_page = 9
    pagination = query.order_by(Job.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False)
    jobs_list  = pagination.items
    categories = Category.query.all()

    # Experience options (for filter dropdown)
    exp_choices = ['0-1 year', '1-3 years', '3-5 years', '5-10 years', '10+ years']

    return render_template('main/jobs.html',
                           jobs=jobs_list,
                           pagination=pagination,
                           categories=categories,
                           exp_choices=exp_choices,
                           search_q=q,
                           search_location=location,
                           sel_category=category_id,
                           sel_job_type=job_type,
                           sel_work_mode=work_mode,
                           sel_experience=experience)


@main.route('/jobs/<int:job_id>')
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    return render_template('main/job_detail.html', job=job)
