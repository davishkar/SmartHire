from datetime import datetime
from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
import re


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ─── Helper ───────────────────────────────────────────────────────────────────
def slugify(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


# ─── 1. Users ────────────────────────────────────────────────────────────────
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id            = db.Column(db.Integer, primary_key=True)
    email         = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role          = db.Column(db.Enum('admin', 'employer', 'seeker'), nullable=False, default='seeker')
    is_verified   = db.Column(db.Boolean, default=False)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)

    seeker_profile   = db.relationship('JobSeeker', backref='user', uselist=False, cascade='all, delete-orphan')
    employer_profile = db.relationship('Employer',  backref='user', uselist=False, cascade='all, delete-orphan')
    activities       = db.relationship('Activity',  backref='user', lazy='dynamic', cascade='all, delete-orphan')

    # Connections sent/received
    sent_connections     = db.relationship('Connection', foreign_keys='Connection.sender_id',
                                           backref='sender', lazy='dynamic', cascade='all, delete-orphan')
    received_connections = db.relationship('Connection', foreign_keys='Connection.receiver_id',
                                           backref='receiver', lazy='dynamic', cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_connected_to(self, other_user_id):
        return Connection.query.filter(
            ((Connection.sender_id == self.id) & (Connection.receiver_id == other_user_id) |
             (Connection.sender_id == other_user_id) & (Connection.receiver_id == self.id)),
            Connection.status == 'accepted'
        ).first() is not None

    def pending_connection_with(self, other_user_id):
        return Connection.query.filter_by(
            sender_id=self.id, receiver_id=other_user_id, status='pending'
        ).first()

    def __repr__(self):
        return f'<User {self.email} [{self.role}]>'


# ─── 2. Job Seekers ───────────────────────────────────────────────────────────
class JobSeeker(db.Model):
    __tablename__ = 'job_seekers'
    id              = db.Column(db.Integer, primary_key=True)
    user_id         = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    username        = db.Column(db.String(80), unique=True, nullable=True)
    full_name       = db.Column(db.String(120), nullable=False)
    headline        = db.Column(db.String(200))          # "Python Dev | MCA Student"
    about           = db.Column(db.Text)
    photo_url       = db.Column(db.String(300))
    skills          = db.Column(db.Text)
    resume_text     = db.Column(db.Text)
    location        = db.Column(db.String(120))
    phone           = db.Column(db.String(20))
    experience_json = db.Column(db.Text)                 # JSON string of experience list
    education_json  = db.Column(db.Text)                 # JSON string of education list

    applications = db.relationship('Application', backref='seeker', lazy='dynamic', cascade='all, delete-orphan')
    endorsements = db.relationship('Endorsement', foreign_keys='Endorsement.seeker_id',
                                   backref='seeker', lazy='dynamic', cascade='all, delete-orphan')

    def get_skills_list(self):
        if not self.skills:
            return []
        return [s.strip() for s in self.skills.split(',') if s.strip()]

    def endorsement_count(self, skill):
        return Endorsement.query.filter_by(seeker_id=self.id, skill_text=skill).count()

    def __repr__(self):
        return f'<JobSeeker {self.full_name}>'


# ─── 3. Employers ─────────────────────────────────────────────────────────────
class Employer(db.Model):
    __tablename__ = 'employers'
    id              = db.Column(db.Integer, primary_key=True)
    user_id         = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    company_name    = db.Column(db.String(150), nullable=False)
    company_slug    = db.Column(db.String(160), unique=True, nullable=True)
    company_desc    = db.Column(db.Text)
    website         = db.Column(db.String(200))
    location        = db.Column(db.String(120))
    industry        = db.Column(db.String(100))
    logo_url        = db.Column(db.String(300))
    total_employees = db.Column(db.String(50))           # "50-200", "1000+"
    is_verified     = db.Column(db.Boolean, default=False)

    jobs      = db.relationship('Job', backref='employer', lazy='dynamic', cascade='all, delete-orphan')
    followers = db.relationship('CompanyFollower', backref='company', lazy='dynamic', cascade='all, delete-orphan')

    @property
    def follower_count(self):
        return self.followers.count()

    def is_followed_by(self, user_id):
        return self.followers.filter_by(user_id=user_id).first() is not None

    def save_slug(self):
        if not self.company_slug:
            self.company_slug = slugify(self.company_name)

    def __repr__(self):
        return f'<Employer {self.company_name}>'


# ─── 4. Categories ────────────────────────────────────────────────────────────
class Category(db.Model):
    __tablename__ = 'categories'
    id   = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)

    def __repr__(self):
        return f'<Category {self.name}>'


# ─── 5. Job-Category Junction ─────────────────────────────────────────────────
job_categories = db.Table(
    'job_categories',
    db.Column('job_id',      db.Integer, db.ForeignKey('jobs.id'),       primary_key=True),
    db.Column('category_id', db.Integer, db.ForeignKey('categories.id'), primary_key=True)
)


# ─── 6. Jobs ──────────────────────────────────────────────────────────────────
class Job(db.Model):
    __tablename__ = 'jobs'
    id               = db.Column(db.Integer, primary_key=True)
    employer_id      = db.Column(db.Integer, db.ForeignKey('employers.id'), nullable=False)
    title            = db.Column(db.String(150), nullable=False)
    description      = db.Column(db.Text, nullable=False)
    location         = db.Column(db.String(120))
    salary           = db.Column(db.String(80))
    job_type         = db.Column(db.Enum('Full-time', 'Part-time', 'Remote', 'Internship', 'Contract'), default='Full-time')
    work_mode        = db.Column(db.Enum('Onsite', 'Remote', 'Hybrid'), default='Onsite')
    required_skills  = db.Column(db.Text)                # comma-separated
    experience_range = db.Column(db.String(50))          # "0-2 years", "5+ years"
    status           = db.Column(db.Enum('open', 'closed'), default='open')
    created_at       = db.Column(db.DateTime, default=datetime.utcnow)

    categories   = db.relationship('Category', secondary=job_categories, backref='jobs', lazy='subquery')
    applications = db.relationship('Application', backref='job', lazy='dynamic', cascade='all, delete-orphan')

    @property
    def applicant_count(self):
        return self.applications.count()

    def get_skills_list(self):
        if not self.required_skills:
            return []
        return [s.strip() for s in self.required_skills.split(',') if s.strip()]

    def __repr__(self):
        return f'<Job {self.title}>'


# ─── 7. Applications ──────────────────────────────────────────────────────────
class Application(db.Model):
    __tablename__ = 'applications'
    id           = db.Column(db.Integer, primary_key=True)
    job_id       = db.Column(db.Integer, db.ForeignKey('jobs.id'),        nullable=False)
    seeker_id    = db.Column(db.Integer, db.ForeignKey('job_seekers.id'), nullable=False)
    status       = db.Column(db.Enum('pending', 'reviewed', 'accepted', 'rejected'), default='pending')
    cover_letter = db.Column(db.Text)
    applied_at   = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Application job={self.job_id} seeker={self.seeker_id} [{self.status}]>'


# ─── 8. Connections ───────────────────────────────────────────────────────────
class Connection(db.Model):
    __tablename__ = 'connections'
    id          = db.Column(db.Integer, primary_key=True)
    sender_id   = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    status      = db.Column(db.Enum('pending', 'accepted', 'rejected'), default='pending')
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Connection {self.sender_id}→{self.receiver_id} [{self.status}]>'


# ─── 9. Endorsements ──────────────────────────────────────────────────────────
class Endorsement(db.Model):
    __tablename__ = 'endorsements'
    id             = db.Column(db.Integer, primary_key=True)
    skill_text     = db.Column(db.String(100), nullable=False)
    seeker_id      = db.Column(db.Integer, db.ForeignKey('job_seekers.id'), nullable=False)
    endorsed_by_id = db.Column(db.Integer, db.ForeignKey('users.id'),       nullable=False)
    created_at     = db.Column(db.DateTime, default=datetime.utcnow)

    endorsed_by = db.relationship('User', foreign_keys=[endorsed_by_id])

    def __repr__(self):
        return f'<Endorsement skill={self.skill_text} seeker={self.seeker_id}>'


# ─── 10. Company Followers ────────────────────────────────────────────────────
class CompanyFollower(db.Model):
    __tablename__ = 'company_followers'
    id          = db.Column(db.Integer, primary_key=True)
    user_id     = db.Column(db.Integer, db.ForeignKey('users.id'),     nullable=False)
    employer_id = db.Column(db.Integer, db.ForeignKey('employers.id'), nullable=False)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', foreign_keys=[user_id])

    def __repr__(self):
        return f'<CompanyFollower user={self.user_id} company={self.employer_id}>'


# ─── 11. Activities ───────────────────────────────────────────────────────────
class Activity(db.Model):
    __tablename__ = 'activities'
    id          = db.Column(db.Integer, primary_key=True)
    user_id     = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    action_type = db.Column(db.String(50), nullable=False)   # 'applied', 'posted_job', 'connected', 'followed'
    description = db.Column(db.String(255))
    target_url  = db.Column(db.String(300))
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Activity {self.action_type} by user={self.user_id}>'


# ─── 12. Conversations ────────────────────────────────────────────────────────
class Conversation(db.Model):
    __tablename__ = 'conversations'
    id              = db.Column(db.Integer, primary_key=True)
    employer_id     = db.Column(db.Integer, db.ForeignKey('employers.id'), nullable=False)
    seeker_id       = db.Column(db.Integer, db.ForeignKey('job_seekers.id'), nullable=False)
    created_at      = db.Column(db.DateTime, default=datetime.utcnow)
    last_message_at = db.Column(db.DateTime, default=datetime.utcnow)

    employer  = db.relationship('Employer',   foreign_keys=[employer_id])
    seeker    = db.relationship('JobSeeker',  foreign_keys=[seeker_id])
    messages  = db.relationship('Message', backref='conversation',
                                 lazy='dynamic', cascade='all, delete-orphan',
                                 order_by='Message.sent_at')

    def unread_count_for(self, user_id):
        from sqlalchemy import text as sa_text
        return self.messages.filter_by(is_read=False).filter(
            Message.sender_id != user_id).count()

    def __repr__(self):
        return f'<Conversation emp={self.employer_id} seeker={self.seeker_id}>'


# ─── 13. Messages ─────────────────────────────────────────────────────────────
class Message(db.Model):
    __tablename__ = 'messages'
    id              = db.Column(db.Integer, primary_key=True)
    conversation_id = db.Column(db.Integer, db.ForeignKey('conversations.id'), nullable=False)
    sender_id       = db.Column(db.Integer, db.ForeignKey('users.id'),         nullable=False)
    body            = db.Column(db.Text, nullable=False)
    is_read         = db.Column(db.Boolean, default=False)
    sent_at         = db.Column(db.DateTime, default=datetime.utcnow)

    sender = db.relationship('User', foreign_keys=[sender_id])

    def __repr__(self):
        return f'<Message conv={self.conversation_id} from={self.sender_id}>'


# ─── 14. Interviews ───────────────────────────────────────────────────────────
class Interview(db.Model):
    __tablename__ = 'interviews'
    id               = db.Column(db.Integer, primary_key=True)
    application_id   = db.Column(db.Integer, db.ForeignKey('applications.id'), nullable=False)
    scheduled_at     = db.Column(db.DateTime, nullable=False)
    format           = db.Column(db.Enum('Online', 'Onsite', 'Phone'), default='Online')
    link_or_location = db.Column(db.String(300))
    notes            = db.Column(db.Text)
    status           = db.Column(db.Enum('scheduled', 'done', 'cancelled'), default='scheduled')
    created_at       = db.Column(db.DateTime, default=datetime.utcnow)

    application = db.relationship('Application',
                                   backref=db.backref('interview', uselist=False,
                                                       cascade='all, delete-orphan'))

    def __repr__(self):
        return f'<Interview app={self.application_id} at={self.scheduled_at}>'

