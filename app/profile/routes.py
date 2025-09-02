import os
from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from ..extensions import db
from ..forms import EditProfileForm

profile_bp = Blueprint("profile", __name__)

@profile_bp.route("/edit_profile", methods=["GET", "POST"])
@login_required
def edit_profile():
    form = EditProfileForm(obj=current_user)

    if form.validate_on_submit():
        # Update fields
        current_user.first_name = form.first_name.data
        current_user.last_name = form.last_name.data
        current_user.sex = form.sex.data
        current_user.dob = form.dob.data
        current_user.phone_number = form.phone_number.data
        current_user.address = form.address.data

        # Handle profile picture upload
        if form.profile_pic.data:
            pic_file = form.profile_pic.data
            filename = secure_filename(pic_file.filename)
            upload_path = os.path.join(
                current_app.root_path, "static/uploads/profile_pics", filename
            )
            pic_file.save(upload_path)
            current_user.profile_pic = filename

        db.session.commit()
        flash("Profile updated successfully", "success")
        return redirect(url_for("profile.edit_profile"))

    # ✅ Correct template path
    return render_template("profile/edit_profile.html", form=form, title="Edit Profile")
import os
from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from ..extensions import db
from ..forms import EditProfileForm

profile_bp = Blueprint("profile", __name__)

@profile_bp.route("/edit_profile", methods=["GET", "POST"])
@login_required
def edit_profile():
    form = EditProfileForm(obj=current_user)

    if form.validate_on_submit():
        # Update fields
        current_user.first_name = form.first_name.data
        current_user.last_name = form.last_name.data
        current_user.sex = form.sex.data
        current_user.dob = form.dob.data
        current_user.phone_number = form.phone_number.data
        current_user.address = form.address.data

        # Handle profile picture upload
        if form.profile_pic.data:
            pic_file = form.profile_pic.data
            filename = secure_filename(pic_file.filename)
            upload_path = os.path.join(
                current_app.root_path, "static/uploads/profile_pics", filename
            )
            pic_file.save(upload_path)
            current_user.profile_pic = filename

        db.session.commit()
        flash("Profile updated successfully", "success")
        return redirect(url_for("profile.edit_profile"))

    # ✅ Correct template path
    return render_template("profile/edit_profile.html", form=form, title="Edit Profile")
