from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, DateField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional
from wtforms.fields import EmailField
from flask_wtf.file import FileField, FileAllowed
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, DateField
from wtforms.validators import DataRequired, Email, EqualTo
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DateField, SubmitField
from wtforms.validators import DataRequired
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length
from flask_wtf import FlaskForm
from wtforms import FloatField, SelectField, SubmitField
from wtforms.validators import DataRequired

class RegistrationForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3, max=25)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField(
        "Confirm Password",
        validators=[DataRequired(), EqualTo("password", message="Passwords must match")]
    )
    submit = SubmitField("Sign Up")


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()], render_kw={"placeholder": "Your Username"})
    password = PasswordField("Password", validators=[DataRequired()], render_kw={"placeholder": "Password"})
    submit = SubmitField("Login")


class ProfileForm(FlaskForm):
    first_name = StringField("First Name", validators=[Optional()])
    last_name = StringField("Last Name", validators=[Optional()])
    sex = SelectField("Sex", choices=[("", "Select sex"), ("M", "Male"), ("F", "Female"), ("O", "Other")], validators=[Optional()])
    dob = DateField("Date of Birth", format="%Y-%m-%d", validators=[Optional()])
    phone_number = StringField("Phone Number", validators=[Optional(), Length(max=15)])
    address = TextAreaField("Address", validators=[Optional()])
    profile_pic = FileField("Profile Picture", validators=[Optional(), FileAllowed(["jpg","jpeg","png","gif"], "Images only!")])
    submit = SubmitField("Save Changes")

class EditProfileForm(FlaskForm):
    first_name = StringField("First Name", validators=[Optional(), Length(max=50)])
    last_name = StringField("Last Name", validators=[Optional(), Length(max=50)])
    sex = SelectField(
        "Sex",
        choices=[("", "Select sex"), ("M", "Male"), ("F", "Female"), ("O", "Other")],
        validators=[Optional()]
    )
    dob = DateField("Date of Birth", format="%Y-%m-%d", validators=[Optional()])
    phone_number = StringField("Phone Number", validators=[Optional(), Length(max=20)])
    address = TextAreaField("Address", validators=[Optional(), Length(max=500)])
    profile_pic = FileField(
        "Profile Picture",
        validators=[Optional(), FileAllowed(["jpg", "jpeg", "png", "gif"], "Images only!")]
    )
    submit = SubmitField("Update")

class AnemiaForm(FlaskForm):
    Gender = SelectField(
        "Gender",
        choices=[("0", "Male"), ("1", "Female")],  # Stored as 0/1
        validators=[DataRequired()],
        render_kw={"class": "form-control", "style": "border:1px solid #ccc; padding:12px; font-size:16px;"}
    )
    Hemoglobin = FloatField("Hemoglobin", validators=[DataRequired()])
    MCH = FloatField("MCH", validators=[DataRequired()])
    MCHC = FloatField("MCHC", validators=[DataRequired()])
    MCV = FloatField("MCV", validators=[DataRequired()])
    Submit = SubmitField("Predict")