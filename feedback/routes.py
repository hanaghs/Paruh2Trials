from flask import Blueprint, render_template, request, redirect, url_for

feedback_bp = Blueprint('feedback', __name__, template_folder='templates', static_folder='static', static_url_path='/feedback_static')

# In-memory storage for feedback
feedbacks = []

@feedback_bp.route('/')
def dashboard():
    return render_template('feedback/dashboard.html', feedbacks=feedbacks)

@feedback_bp.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form.get('name')
        rating = int(request.form.get('rating'))
        comments = request.form.get('comments')
        
        # Simple sentiment logic based on rating
        sentiment = 'positive' if rating >= 4 else ('negative' if rating <= 2 else 'neutral')
        
        feedback_entry = {
            'name': name,
            'rating': rating,
            'comments': comments,
            'sentiment': sentiment
        }
        feedbacks.append(feedback_entry)
        return redirect(url_for('feedback.dashboard'))
        
    return render_template('feedback/form.html')