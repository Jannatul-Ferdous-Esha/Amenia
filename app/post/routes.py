from flask import Blueprint, render_template

post_bp = Blueprint('post', __name__, template_folder='templates')

@post_bp.route('/new')
def new():
    return render_template('post/new.html')  # Make sure new.html is in templates folder
