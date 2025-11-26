from flask import Blueprint, render_template

post_bp = Blueprint('post', __name__, template_folder='../templates/post')

@post_bp.route('/new')
def new():
    return render_template('new.html')  # Ensure new.html is inside app/templates/post/
