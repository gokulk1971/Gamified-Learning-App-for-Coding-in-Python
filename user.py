from flask import Blueprint, request, jsonify
from flask_login import current_user, login_required
from models import db, User

user_bp = Blueprint('user', __name__)

@user_bp.route('/add-xp', methods=['POST'])
@login_required
def add_xp():
    data = request.json
    points = data.get('points', 0)
    
    if not current_user.is_authenticated:
        return jsonify({'success': False, 'message': 'User not logged in'}), 401
    
    # Add XP to the user
    current_user.xp += points
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'XP added successfully',
        'xp': current_user.xp
    })

@user_bp.route('/get-xp')
@login_required
def get_xp():
    if not current_user.is_authenticated:
        return jsonify({'success': False, 'message': 'User not logged in'}), 401
    
    return jsonify({
        'success': True,
        'xp': current_user.xp,
        'username': current_user.username
    })

@user_bp.route('/leaderboard')
def get_leaderboard():
    # Get all users ordered by XP (descending)
    users = User.query.order_by(User.xp.desc()).limit(10).all()
    
    leaderboard_data = []
    for i, user in enumerate(users, 1):
        leaderboard_data.append({
            'rank': i,
            'username': user.username,
            'xp': user.xp
        })
    
    return jsonify({'users': leaderboard_data})
