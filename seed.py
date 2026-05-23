"""
seed.py – Drop all tables and populate SmartHire with full LinkedIn-style demo data.
Run AFTER creating the 'smarthire' database in phpMyAdmin.
  python seed.py
"""
from app import create_app, db
from app.models import (User, JobSeeker, Employer, Category, Job, Application,
                         Connection, Endorsement, CompanyFollower, Activity,
                         Conversation, Message, Interview)
import re

app = create_app()

CATEGORIES = [
    'Technology', 'Engineering', 'Marketing', 'Design',
    'Finance', 'Healthcare', 'Education', 'Sales',
    'Data Science', 'Customer Support'
]


def slugify(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


def seed():
    with app.app_context():
        print('🗑  Dropping and recreating all tables…')
        db.drop_all()
        db.create_all()

        print('🌱  Seeding SmartHire (LinkedIn edition)…')

        # ── Categories ────────────────────────────────────────────────────
        cats = {}
        for name in CATEGORIES:
            c = Category(name=name)
            db.session.add(c)
            db.session.flush()
            cats[name] = c

        # ── Admin ─────────────────────────────────────────────────────────
        admin = User(email='admin@smarthire.com', role='admin', is_verified=True)
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.flush()

        # ── Employers ─────────────────────────────────────────────────────
        employers_raw = [
            ('tech@company.com', 'employer123', 'TechCorp Solutions',
             'Industry-leading software development firm building the next generation of cloud products.',
             'Technology', 'San Francisco, CA', 'https://techcorp.example.com',
             'https://ui-avatars.com/api/?name=TC&size=80&background=3b82f6&color=fff',
             '500-1000', True),
            ('hr@designhub.com', 'employer123', 'DesignHub',
             'A creative agency focused on UX, branding and motion design for startups and Fortune 500 companies.',
             'Design', 'New York, NY', 'https://designhub.example.com',
             'https://ui-avatars.com/api/?name=DH&size=80&background=8b5cf6&color=fff',
             '50-200', True),
            ('recruit@financeplus.com', 'employer123', 'FinancePlus',
             'Global financial services and investment consulting trusted by 300+ enterprise clients worldwide.',
             'Finance', 'London, UK', 'https://financeplus.example.com',
             'https://ui-avatars.com/api/?name=FP&size=80&background=10b981&color=fff',
             '1000+', False),
        ]
        emp_objs = []
        for email, pwd, company, desc, industry, loc, web, logo, size, verified in employers_raw:
            u = User(email=email, role='employer', is_verified=verified)
            u.set_password(pwd)
            db.session.add(u)
            db.session.flush()
            slug = slugify(company)
            e = Employer(user_id=u.id, company_name=company, company_slug=slug,
                         company_desc=desc, industry=industry, location=loc,
                         website=web, logo_url=logo, total_employees=size,
                         is_verified=verified)
            db.session.add(e)
            db.session.flush()
            emp_objs.append(e)

        # ── Jobs ──────────────────────────────────────────────────────────
        jobs_raw = [
            (0, 'Senior Python Developer', 'San Francisco, CA', '$120k–$150k', 'Full-time', 'Onsite', '3-5 years',
             'Python, Flask, PostgreSQL, REST APIs',
             'We are looking for an experienced Python developer to join our backend team.\n\nRequirements:\n- 5+ years Python\n- Flask or Django\n- PostgreSQL / MySQL\n- REST API design',
             ['Technology', 'Data Science']),
            (0, 'DevOps Engineer', 'Remote', '$100k–$130k', 'Remote', 'Remote', '3-5 years',
             'Docker, Kubernetes, AWS, Terraform, CI/CD',
             'Own our cloud infrastructure on AWS. Manage CI/CD pipelines and Kubernetes clusters.\n\nRequirements:\n- Docker & Kubernetes\n- AWS / GCP\n- Terraform',
             ['Technology', 'Engineering']),
            (0, 'Junior Frontend Developer', 'San Francisco, CA', '$70k–$90k', 'Full-time', 'Hybrid', '0-1 year',
             'React, TypeScript, Tailwind CSS, HTML, CSS',
             'Join our dynamic frontend team building next-gen UIs with React and TypeScript.\n\nRequirements:\n- React or Vue.js\n- HTML/CSS/JS\n- Tailwind CSS is a plus',
             ['Technology', 'Design']),
            (1, 'UI/UX Designer', 'New York, NY', '$80k–$110k', 'Full-time', 'Hybrid', '3-5 years',
             'Figma, Sketch, Adobe XD, User Research, Prototyping',
             'Design beautiful, user-friendly interfaces for web and mobile.\n\nRequirements:\n- Figma / Sketch\n- User research experience\n- 3+ years experience',
             ['Design']),
            (1, 'Motion Designer (Internship)', 'Remote', '$2,000/month', 'Internship', 'Remote', '0-1 year',
             'After Effects, Lottie, Premiere Pro, Motion Graphics',
             'Create engaging animations and motion graphics for our brand campaigns.\n\nRequirements:\n- After Effects / Lottie\n- Portfolio required',
             ['Design', 'Marketing']),
            (2, 'Financial Analyst', 'London, UK', '£60k–£80k', 'Full-time', 'Onsite', '1-3 years',
             'Excel, Python, Financial Modelling, Bloomberg, CFA',
             'Analyse financial data, build models, and support investment decisions.\n\nRequirements:\n- CFA or equivalent\n- Excel / Python\n- 3+ years in finance',
             ['Finance']),
            (2, 'Risk Management Consultant', 'London, UK', '£70k–£90k', 'Contract', 'Hybrid', '5-10 years',
             'Basel III, COSO, Risk Frameworks, Excel, Risk Analytics',
             'Provide expert risk analysis for our UK enterprise clients.\n\nRequirements:\n- Risk frameworks (Basel III, COSO)\n- 5+ years consulting',
             ['Finance', 'Education']),
        ]
        job_objs = []
        for emp_idx, title, loc, salary, jtype, wmode, exp_range, skills, desc, cat_names in jobs_raw:
            j = Job(employer_id=emp_objs[emp_idx].id,
                    title=title, location=loc, salary=salary,
                    job_type=jtype, work_mode=wmode, experience_range=exp_range,
                    required_skills=skills, description=desc, status='open')
            for cn in cat_names:
                if cn in cats:
                    j.categories.append(cats[cn])
            db.session.add(j)
            db.session.flush()
            job_objs.append(j)

            # Activity: job posted
            db.session.add(Activity(
                user_id=emp_objs[emp_idx].user_id,
                action_type='posted_job',
                description=f'{emp_objs[emp_idx].company_name} posted: {title}',
                target_url=f'/jobs/{j.id}'
            ))

        # ── Seekers ───────────────────────────────────────────────────────
        seekers_raw = [
            ('john@seeker.com',  'seeker123', 'johndoe',    'John Doe',
             'Python Developer | Backend Engineer',
             'Passionate backend developer with strong expertise in Python, Flask and cloud databases. I love building scalable APIs and distributed systems.',
             'Python, Flask, PostgreSQL, REST APIs, Docker, Redis',
             'Senior Python Developer at StartupXYZ (2022–Present)\nBackend Engineer at TechAgency (2020–2022)',
             'BCA – Mumbai University (2017–2020)\nMCA – Pune University (2020–2022)',
             'Experienced backend developer with 4 years in Python and Flask. Passionate about clean code and scalable systems.',
             'New York, NY', '+1-555-0100'),
            ('jane@seeker.com',  'seeker123', 'janesmith',  'Jane Smith',
             'Frontend Developer | UX Enthusiast',
             'Creative frontend developer who bridges the gap between design and code. I build beautiful interfaces with React and love working with Figma.',
             'React, TypeScript, Tailwind CSS, Figma, Vue.js, HTML, CSS',
             'Frontend Developer at DigitalAgency (2021–Present)\nUI Engineer (Freelance, 2019–2021)',
             'B.Sc Computer Science – Stanford (2016–2020)',
             'Passionate frontend developer and part-time designer.',
             'San Francisco, CA', '+1-555-0101'),
            ('alice@seeker.com', 'seeker123', 'alicejohnson', 'Alice Johnson',
             'Financial Analyst | CFA Level 2 | Investment Banking',
             'Finance professional with 5 years in investment banking and financial modelling. CFA Level 2 candidate.',
             'Financial Modelling, Excel, Python, CFA, Bloomberg, Risk Analysis',
             'Associate Analyst at Goldman Sachs (2021–Present)\nJunior Analyst at KPMG (2019–2021)',
             'MSc Finance – London School of Economics (2019–2020)\nBSc Economics – Oxford (2016–2019)',
             'Finance professional with 5 years in investment banking.',
             'London, UK', '+44-7700-900001'),
            ('bob@seeker.com',   'seeker123', 'bobmartinez', 'Bob Martinez',
             'DevOps Engineer | AWS Certified | Cloud Enthusiast',
             'Cloud-native engineer obsessed with automation, infrastructure as code, and DevOps culture.',
             'DevOps, Docker, Kubernetes, AWS, Terraform, Ansible, CI/CD',
             'Senior DevOps at CloudFirst (2022–Present)\nInfra Engineer at FinTechCo (2020–2022)',
             'B.Tech Computer Science – IIT Delhi (2016–2020)',
             'Cloud engineer passionate about automation and infrastructure.',
             'Remote', '+1-555-0102'),
            ('sara@seeker.com',  'seeker123', 'sarakhan',   'Sara Khan',
             'UI/UX Designer | Figma Expert | Product Designer',
             'Creative UX designer with a strong portfolio spanning mobile apps, SaaS dashboards and e-commerce platforms.',
             'UI/UX, Figma, Adobe XD, User Research, Prototyping, Motion Design',
             'Lead UX Designer at ProductCo (2022–Present)\nUI Designer at CreativeStudio (2020–2022)',
             'B.Des – NID Ahmedabad (2016–2020)',
             'Creative UX designer with a strong portfolio in mobile apps.',
             'New York, NY', '+1-555-0103'),
        ]
        seeker_objs = []
        for email, pwd, username, name, headline, about, skills, exp, edu, resume, loc, phone in seekers_raw:
            u = User(email=email, role='seeker')
            u.set_password(pwd)
            db.session.add(u)
            db.session.flush()
            s = JobSeeker(user_id=u.id, username=username, full_name=name,
                          headline=headline, about=about,
                          skills=skills, resume_text=resume,
                          experience_json=exp, education_json=edu,
                          location=loc, phone=phone)
            db.session.add(s)
            db.session.flush()
            seeker_objs.append(s)

        # ── Applications ──────────────────────────────────────────────────
        apps_raw = [
            (0, 0, 'reviewed',  'I have 4 years of Flask experience and would love to contribute to TechCorp.'),
            (0, 1, 'pending',   'Highly interested in this DevOps role.'),
            (1, 2, 'accepted',  'As a frontend dev, I am excited to work on your UI team.'),
            (1, 3, 'pending',   'My Figma portfolio showcases work for 10+ products.'),
            (2, 5, 'accepted',  'My CFA background makes me a strong fit for this analyst role.'),
            (2, 6, 'reviewed',  'I have extensive risk framework experience across Basel III.'),
            (3, 1, 'rejected',  "Eager to bring my AWS skills to TechCorp's infrastructure."),
            (4, 3, 'pending',   "I have 3 years of UX research experience and love DesignHub's work."),
            (4, 4, 'reviewed',  'Motion design is my passion – portfolio attached.'),
            (0, 5, 'pending',   'Exploring finance roles as a Python-savvy developer.'),
        ]
        for sk_idx, job_idx, status, cover in apps_raw:
            app_obj = Application(job_id=job_objs[job_idx].id,
                                  seeker_id=seeker_objs[sk_idx].id,
                                  status=status, cover_letter=cover)
            db.session.add(app_obj)
            db.session.add(Activity(
                user_id=seeker_objs[sk_idx].user_id,
                action_type='applied',
                description=f'{seeker_objs[sk_idx].full_name} applied to {job_objs[job_idx].title}',
                target_url=f'/jobs/{job_objs[job_idx].id}'
            ))

        # ── Connections ───────────────────────────────────────────────────
        connections_raw = [
            (0, 1, 'accepted'),   # John ↔ Jane
            (0, 2, 'accepted'),   # John ↔ Alice
            (1, 4, 'accepted'),   # Jane ↔ Sara
            (3, 0, 'pending'),    # Bob → John (pending)
            (2, 4, 'pending'),    # Alice → Sara (pending)
        ]
        for s_idx, r_idx, status in connections_raw:
            c = Connection(sender_id=seeker_objs[s_idx].user_id,
                           receiver_id=seeker_objs[r_idx].user_id,
                           status=status)
            db.session.add(c)
            if status == 'accepted':
                db.session.add(Activity(
                    user_id=seeker_objs[s_idx].user_id,
                    action_type='connected',
                    description=f'{seeker_objs[s_idx].full_name} connected with {seeker_objs[r_idx].full_name}'
                ))

        # ── Endorsements ──────────────────────────────────────────────────
        endorsements_raw = [
            # (seeker_idx, skill, endorsed_by_seeker_idx)
            (0, 'Python',    1),
            (0, 'Flask',     4),
            (0, 'Python',    4),
            (1, 'React',     0),
            (1, 'Figma',     4),
            (1, 'Tailwind CSS', 0),
            (4, 'UI/UX',     1),
            (4, 'Figma',     0),
            (4, 'Figma',     1),
            (2, 'Financial Modelling', 0),
            (3, 'Docker',    0),
            (3, 'Kubernetes', 1),
        ]
        for sk_idx, skill, by_idx in endorsements_raw:
            db.session.add(Endorsement(
                seeker_id=seeker_objs[sk_idx].id,
                skill_text=skill,
                endorsed_by_id=seeker_objs[by_idx].user_id
            ))
            db.session.add(Activity(
                user_id=seeker_objs[by_idx].user_id,
                action_type='endorsed',
                description=f'{seeker_objs[by_idx].full_name} endorsed {seeker_objs[sk_idx].full_name} for {skill}',
                target_url=f'/profile/{seeker_objs[sk_idx].username}'
            ))

        # ── Company Followers ─────────────────────────────────────────────
        followers_raw = [
            (0, 0),   # John follows TechCorp
            (1, 0),   # Jane follows TechCorp
            (1, 1),   # Jane follows DesignHub
            (4, 1),   # Sara follows DesignHub
            (2, 2),   # Alice follows FinancePlus
            (3, 0),   # Bob follows TechCorp
        ]
        for sk_idx, emp_idx in followers_raw:
            db.session.add(CompanyFollower(
                user_id=seeker_objs[sk_idx].user_id,
                employer_id=emp_objs[emp_idx].id
            ))
            db.session.add(Activity(
                user_id=seeker_objs[sk_idx].user_id,
                action_type='followed',
                description=f'{seeker_objs[sk_idx].full_name} started following {emp_objs[emp_idx].company_name}',
                target_url=f'/company/{emp_objs[emp_idx].company_slug}'
            ))

        db.session.commit()

        # ── Conversations + Messages ───────────────────────────────────────
        # app IDs after commit: John applied to job[0] → app_id=1, Jane applied job[2] → app_id=3
        # TechCorp (emp_objs[0]) ↔ John (seeker_objs[0])
        conv1 = Conversation(employer_id=emp_objs[0].id, seeker_id=seeker_objs[0].id)
        db.session.add(conv1)
        db.session.flush()
        for sender_idx, body in [
            (emp_objs[0].user_id,     'Hi John! We reviewed your application for Senior Python Developer and are impressed by your experience.'),
            (seeker_objs[0].user_id,  'Thank you! I am very excited about this opportunity at TechCorp.'),
            (emp_objs[0].user_id,     'Can you share more about your experience with Flask REST APIs?'),
            (seeker_objs[0].user_id,  'Sure! I have built 5+ production REST APIs with Flask, Redis caching, and PostgreSQL over 4 years.'),
            (emp_objs[0].user_id,     'Great. We would like to schedule a technical interview. Are you available this week?'),
            (seeker_objs[0].user_id,  'Yes, I am available Tuesday and Thursday afternoon.'),
        ]:
            db.session.add(Message(conversation_id=conv1.id, sender_id=sender_idx, body=body, is_read=True))

        # DesignHub (emp_objs[1]) ↔ Sara Khan (seeker_objs[4])
        conv2 = Conversation(employer_id=emp_objs[1].id, seeker_id=seeker_objs[4].id)
        db.session.add(conv2)
        db.session.flush()
        for sender_idx, body in [
            (seeker_objs[4].user_id,  'Hi DesignHub! I applied for the UI/UX Designer role. I love your design portfolio!'),
            (emp_objs[1].user_id,     'Hi Sara! We loved your Figma portfolio. Could you tell us about your product design process?'),
            (seeker_objs[4].user_id,  'I follow a double-diamond process: discover, define, design, deliver. I always start with user research.'),
            (emp_objs[1].user_id,     'Perfect. We will be in touch soon with next steps.'),
        ]:
            db.session.add(Message(conversation_id=conv2.id, sender_id=sender_idx, body=body, is_read=True))

        # FinancePlus (emp_objs[2]) ↔ Alice (seeker_objs[2])
        conv3 = Conversation(employer_id=emp_objs[2].id, seeker_id=seeker_objs[2].id)
        db.session.add(conv3)
        db.session.flush()
        for sender_idx, body, read in [
            (emp_objs[2].user_id,     'Hello Alice! You are a strong match for our Financial Analyst role.', True),
            (seeker_objs[2].user_id,  'Thank you! I am very interested. When shall we discuss further?', True),
            (emp_objs[2].user_id,     'We would like to invite you for a technical interview next Monday at 2pm.', False),
        ]:
            db.session.add(Message(conversation_id=conv3.id, sender_id=sender_idx, body=body, is_read=read))

        # ── Interviews ────────────────────────────────────────────────────
        from datetime import datetime, timedelta
        # We need application IDs — query them
        db.session.commit()
        app1 = Application.query.filter_by(seeker_id=seeker_objs[0].id).filter(
            Application.job_id == job_objs[0].id).first()
        app2 = Application.query.filter_by(seeker_id=seeker_objs[2].id).filter(
            Application.job_id == job_objs[5].id).first()
        app3 = Application.query.filter_by(seeker_id=seeker_objs[1].id).filter(
            Application.job_id == job_objs[2].id).first()

        now = datetime.utcnow()
        interviews_raw = [
            (app1, now + timedelta(days=3, hours=10), 'Online',  'https://meet.google.com/abc-defg-hij', 'Discuss Flask REST API experience and system design'),
            (app2, now + timedelta(days=5, hours=14), 'Onsite',  'FinancePlus London HQ, 123 Bank Street',  'Bring portfolio and CFA certificates'),
            (app3, now + timedelta(days=1, hours=11), 'Online',  'https://zoom.us/j/12345678',              'React/TypeScript live coding session'),
        ]
        for app_obj, sched_at, fmt, loc, notes in interviews_raw:
            if app_obj:
                iv = Interview(application_id=app_obj.id, scheduled_at=sched_at,
                               format=fmt, link_or_location=loc, notes=notes)
                db.session.add(iv)
                app_obj.status = 'reviewed'

        db.session.commit()

        print('\n✅  Seed complete! All 14 tables populated.')
        print('\n📌  Demo Credentials:')
        print('   👑 Admin:    admin@smarthire.com   / admin123')
        print('   🏢 Employer: tech@company.com       / employer123')
        print('   🎯 Seeker:   john@seeker.com        / seeker123')
        print('\n🌐  Public profiles:')
        for s in seeker_objs:
            print(f'   /profile/{s.username}')
        print('\n🏢  Company pages:')
        for e in emp_objs:
            print(f'   /company/{e.company_slug}')
        print('\n💬  Chat inbox: /chat/inbox')
        print('📅  Interviews: /seeker/interviews  (login as john@seeker.com)')


if __name__ == '__main__':
    seed()

