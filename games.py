from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user

games = Blueprint('games', __name__)

# Example: Get game data for a level
@games.route('/games/<level>', methods=['GET'])
@login_required
def get_games(level):
    # Fetch games/questions for the given level from DB or static files
    # Example response:
    if level == "beginner":
        return jsonify({
            "games": [
                {"type": "mcq", "question": "What does len('Python') return?", "options": [5, 6, 7], "answer": 6},
                {"type": "fill_blank", "question": "Complete: for i in ___(5):", "answer": "range"},
                # ... more
            ]
        })
    # Add for intermediate, advanced, etc.
    return jsonify({"games": []})

# Example: Validate answer and update XP
@games.route('/games/<level>/submit', methods=['POST'])
@login_required
def submit_answer(level):
    data = request.json
    # Validate answer (logic depends on game type)
    # If correct, add XP
    correct = data.get('correct', False)
    if correct:
        current_user.xp += 10
        db.session.commit()
    return jsonify({'xp': current_user.xp, 'correct': correct})
