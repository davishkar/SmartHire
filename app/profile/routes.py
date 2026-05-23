from flask import render_template, redirect, url_for, flash, request, abort, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import JobSeeker, User, Endorsement, Connection, Activity
from app.profile import profile


def _log_activity(user_id, action_type, description, target_url=''):
    db.session.add(Activity(user_id=user_id, action_type=action_type,
                            description=description, target_url=target_url))


# ── Public Profile ────────────────────────────────────────────────────────────
@profile.route('/<username>')
def public_profile(username):
    sk = JobSeeker.query.filter_by(username=username).first_or_404()
    user = sk.user
    skills = sk.get_skills_list()

    # Build endorsement dict: {skill: count}
    endorsements = {s: sk.endorsement_count(s) for s in skills}

    # Check if current user already endorsed each skill
    my_endorsements = set()
    can_endorse = False
    connection_status = None

    if current_user.is_authenticated and current_user.id != user.id:
        can_endorse = current_user.role == 'seeker'
        for s in skills:
            if Endorsement.query.filter_by(seeker_id=sk.id,
                                            skill_text=s,
                                            endorsed_by_id=current_user.id).first():
                my_endorsements.add(s)

        # Connection status
        c = Connection.query.filter(
            ((Connection.sender_id == current_user.id) & (Connection.receiver_id == user.id)) |
            ((Connection.sender_id == user.id) & (Connection.receiver_id == current_user.id))
        ).first()
        connection_status = c.status if c else None

    return render_template('profile/public_profile.html',
                           sk=sk, user=user, skills=skills,
                           endorsements=endorsements,
                           my_endorsements=my_endorsements,
                           can_endorse=can_endorse,
                           connection_status=connection_status)


# ── Endorse a Skill ───────────────────────────────────────────────────────────
@profile.route('/endorse/<int:seeker_id>/<skill>', methods=['POST'])
@login_required
def endorse_skill(seeker_id, skill):
    if current_user.role != 'seeker':
        abort(403)
    sk = JobSeeker.query.get_or_404(seeker_id)
    if sk.user_id == current_user.id:
        flash('You cannot endorse your own skills.', 'warning')
        return redirect(url_for('profile.public_profile', username=sk.username))

    existing = Endorsement.query.filter_by(seeker_id=seeker_id,
                                            skill_text=skill,
                                            endorsed_by_id=current_user.id).first()
    if existing:
        db.session.delete(existing)
        flash(f'Endorsement for "{skill}" removed.', 'info')
    else:
        db.session.add(Endorsement(seeker_id=seeker_id, skill_text=skill,
                                    endorsed_by_id=current_user.id))
        _log_activity(current_user.id, 'endorsed',
                      f'Endorsed {sk.full_name} for {skill}',
                      url_for('profile.public_profile', username=sk.username))
        flash(f'You endorsed "{skill}"!', 'success')
    db.session.commit()
    return redirect(url_for('profile.public_profile', username=sk.username))


# ── Send Connection Request ───────────────────────────────────────────────────
@profile.route('/connect/<int:user_id>', methods=['POST'])
@login_required
def send_connection(user_id):
    if current_user.id == user_id:
        flash('Cannot connect with yourself.', 'warning')
        return redirect(request.referrer or url_for('main.index'))

    existing = Connection.query.filter(
        ((Connection.sender_id == current_user.id) & (Connection.receiver_id == user_id)) |
        ((Connection.sender_id == user_id) & (Connection.receiver_id == current_user.id))
    ).first()

    if existing:
        flash('Connection request already exists.', 'info')
    else:
        db.session.add(Connection(sender_id=current_user.id, receiver_id=user_id))
        db.session.commit()
        flash('Connection request sent!', 'success')
    return redirect(request.referrer or url_for('main.index'))


# ── Respond to Connection ─────────────────────────────────────────────────────
@profile.route('/connect/<int:conn_id>/respond', methods=['POST'])
@login_required
def respond_connection(conn_id):
    conn = Connection.query.get_or_404(conn_id)
    if conn.receiver_id != current_user.id:
        abort(403)
    action = request.form.get('action')
    if action == 'accept':
        conn.status = 'accepted'
        _log_activity(current_user.id, 'connected',
                      f'Connected with {conn.sender.email}')
        flash('Connection accepted!', 'success')
    elif action == 'reject':
        conn.status = 'rejected'
        flash('Connection declined.', 'info')
    db.session.commit()
    return redirect(url_for('seeker.connections'))


# ── Connections Page ─────────────────────────────────────────────────────────
@profile.route('/connections')
@login_required
def connections():
    pending_in  = Connection.query.filter_by(receiver_id=current_user.id, status='pending').all()
    accepted    = Connection.query.filter(
        ((Connection.sender_id == current_user.id) | (Connection.receiver_id == current_user.id)),
        Connection.status == 'accepted'
    ).all()
    return render_template('profile/connections.html',
                           pending_in=pending_in, accepted=accepted)
