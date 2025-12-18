from flask import Blueprint, render_template, request, redirect, url_for, flash
from .mongo import mongo  # Assuming you are using MongoDB

feedback_bp = Blueprint('feedback', __name__)

@feedback_bp.route('/feedback', methods=['GET', 'POST'])
def submit_feedback():
    if request.method == 'POST':
        email = request.form.get('email')
        user_feedback = request.form.get('feedback')

        # Save feedback to database (MongoDB)
        mongo.db.feedback.insert_one({'email': email, 'feedback': user_feedback})

        # Flash a success message
        flash('Thank you for your feedback!', 'success')

        # Redirect to index page after feedback is submitted
        return redirect(url_for('main.index'))

    return render_template('feedback.html')
