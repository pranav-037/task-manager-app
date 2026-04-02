# forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError
from models import User  # Import User model to check uniqueness

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[
        DataRequired(message='Username is required'),
        Length(min=3, max=80, message='Username must be between 3 and 80 characters')
    ])
    password = PasswordField('Password', validators=[
        DataRequired(message='Password is required'),
        Length(min=6, message='Password must be at least 6 characters')
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(message='Please confirm your password')
    ])
    submit = SubmitField('Register')
    
    def validate_username(self, username):
        """Custom validator: check if username already exists."""
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already taken. Please choose a different one.')
    
    def validate_confirm_password(self, confirm_password):
        """Check that password and confirmation match."""
        if self.password.data != confirm_password.data:
            raise ValidationError('Passwords do not match.')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class TaskForm(FlaskForm):
    title = StringField('Title', validators=[
        DataRequired(message='Title is required'),
        Length(max=100)
    ])
    description = TextAreaField('Description', validators=[Length(max=500)])
    due_date = StringField('Due Date (YYYY-MM-DD)', validators=[Length(max=20)])
    status = BooleanField('Completed', default=False)
    submit = SubmitField('Save Task')