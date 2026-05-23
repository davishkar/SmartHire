from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app import db
from app.models import Conversation, Message, Employer, JobSeeker
from app.chat import chat
from datetime import datetime


def _get_emp_sk():
    """Return (employer_record, seeker_record) for the current user, else None."""
    emp = current_user.employer_profile if current_user.role == 'employer' else None
    sk  = current_user.seeker_profile  if current_user.role == 'seeker'   else None
    return emp, sk


def _mark_read(conv, user_id):
    """Mark all messages in a conversation not sent by this user as read."""
    from app.models import Message as Msg
    unread = Msg.query.filter_by(conversation_id=conv.id, is_read=False).filter(
        Msg.sender_id != user_id).all()
    for m in unread:
        m.is_read = True
    if unread:
        db.session.commit()


# ── Inbox ─────────────────────────────────────────────────────────────────────
@chat.route('/inbox')
@login_required
def inbox():
    if current_user.role == 'employer':
        emp = current_user.employer_profile
        convs = Conversation.query.filter_by(employer_id=emp.id)\
                    .order_by(Conversation.last_message_at.desc()).all()
    elif current_user.role == 'seeker':
        sk = current_user.seeker_profile
        convs = Conversation.query.filter_by(seeker_id=sk.id)\
                    .order_by(Conversation.last_message_at.desc()).all()
    else:
        abort(403)

    from app.models import Message as Msg
    last_msgs    = {c.id: Msg.query.filter_by(conversation_id=c.id).order_by(Msg.sent_at.desc()).first() for c in convs}
    unread_counts = {c.id: Msg.query.filter_by(conversation_id=c.id, is_read=False).filter(Msg.sender_id != current_user.id).count() for c in convs}
    return render_template('chat/inbox.html', convs=convs, last_msgs=last_msgs, unread_counts=unread_counts)


# ── Start or Open a Conversation ──────────────────────────────────────────────
@chat.route('/start/<int:seeker_id>', methods=['POST'])
@login_required
def start_conversation(seeker_id):
    if current_user.role != 'employer':
        abort(403)
    emp = current_user.employer_profile
    # Reuse existing conversation if one already exists
    conv = Conversation.query.filter_by(employer_id=emp.id, seeker_id=seeker_id).first()
    if not conv:
        conv = Conversation(employer_id=emp.id, seeker_id=seeker_id)
        db.session.add(conv)
        db.session.commit()
    return redirect(url_for('chat.conversation', conv_id=conv.id))


# ── Conversation View ─────────────────────────────────────────────────────────
@chat.route('/<int:conv_id>')
@login_required
def conversation(conv_id):
    conv = Conversation.query.get_or_404(conv_id)
    # Access check
    if current_user.role == 'employer' and conv.employer.user_id != current_user.id:
        abort(403)
    if current_user.role == 'seeker' and conv.seeker.user_id != current_user.id:
        abort(403)
    _mark_read(conv, current_user.id)
    messages = conv.messages.order_by(Message.sent_at).all()
    return render_template('chat/conversation.html', conv=conv, messages=messages)


# ── Send Message ──────────────────────────────────────────────────────────────
@chat.route('/<int:conv_id>/send', methods=['POST'])
@login_required
def send_message(conv_id):
    conv = Conversation.query.get_or_404(conv_id)
    if current_user.role == 'employer' and conv.employer.user_id != current_user.id:
        abort(403)
    if current_user.role == 'seeker' and conv.seeker.user_id != current_user.id:
        abort(403)
    body = request.form.get('body', '').strip()
    if body:
        msg = Message(conversation_id=conv_id, sender_id=current_user.id, body=body)
        conv.last_message_at = datetime.utcnow()
        db.session.add(msg)
        db.session.commit()
    return redirect(url_for('chat.conversation', conv_id=conv_id))


# ── Unread count helper (used in base template) ───────────────────────────────
@chat.app_context_processor
def inject_unread_count():
    if not current_user or not current_user.is_authenticated:
        return {'unread_chat_count': 0}
    try:
        if current_user.role == 'employer' and current_user.employer_profile:
            emp = current_user.employer_profile
            convs = Conversation.query.filter_by(employer_id=emp.id).all()
        elif current_user.role == 'seeker' and current_user.seeker_profile:
            sk = current_user.seeker_profile
            convs = Conversation.query.filter_by(seeker_id=sk.id).all()
        else:
            return {'unread_chat_count': 0}
        total = sum(c.unread_count_for(current_user.id) for c in convs)
        return {'unread_chat_count': total}
    except Exception:
        return {'unread_chat_count': 0}
