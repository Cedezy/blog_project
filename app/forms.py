from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, TextAreaField, SelectField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError, Length
from app.models import User, Category
import re

class RegistrationForm(FlaskForm):
    """User registration form"""
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=80, message='Username must be between 3 and 80 characters')
    ])
    email = StringField('Email', validators=[
        DataRequired(),
        Email(message='Invalid email address')
    ])
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=6, message='Password must be at least 6 characters')
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(),
        EqualTo('password', message='Passwords must match')
    ])
    submit = SubmitField('Register')
    
    def validate_username(self, username):
        """Check if username already exists"""
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already taken')
        if not re.match(r'^[a-zA-Z0-9_-]+$', username.data):
            raise ValidationError('Username can only contain letters, numbers, underscores, and hyphens')
    
    def validate_email(self, email):
        """Check if email already exists"""
        user = User.query.filter_by(email=email.data.lower()).first()
        if user:
            raise ValidationError('Email already registered')

class LoginForm(FlaskForm):
    """User login form"""
    email = StringField('Email', validators=[
        DataRequired(),
        Email(message='Invalid email address')
    ])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')

class UpdateProfileForm(FlaskForm):
    """Update user profile form"""
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=80)
    ])
    email = StringField('Email', validators=[
        DataRequired(),
        Email()
    ])
    bio = TextAreaField('Bio', validators=[Length(max=500)])
    avatar = FileField('Profile Picture', validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif'], 'Images only (jpg, jpeg, png, gif)')
    ])
    submit = SubmitField('Update Profile')
    
    def validate_username(self, username):
        """Check if username exists (excluding current user)"""
        if username.data != User.query.get(self.user_id).username:
            user = User.query.filter_by(username=username.data).first()
            if user:
                raise ValidationError('Username already taken')
    
    def validate_email(self, email):
        """Check if email exists (excluding current user)"""
        if email.data != User.query.get(self.user_id).email:
            user = User.query.filter_by(email=email.data.lower()).first()
            if user:
                raise ValidationError('Email already registered')

class CreatePostForm(FlaskForm):
    """Create/edit blog post form"""
    title = StringField('Title', validators=[
        DataRequired(),
        Length(min=5, max=200, message='Title must be between 5 and 200 characters')
    ])
    excerpt = StringField('Excerpt', validators=[
        Length(max=500, message='Excerpt must not exceed 500 characters')
    ])
    content = TextAreaField('Content', validators=[
        DataRequired(),
        Length(min=50, message='Content must be at least 50 characters')
    ])
    category = SelectField('Category', coerce=int, validators=[DataRequired()])
    featured_image = FileField('Featured Image', validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif', 'webp'], 'Images only')
    ])
    is_published = BooleanField('Publish Post')
    submit = SubmitField('Save Post')
    
    def __init__(self, *args, **kwargs):
        super(CreatePostForm, self).__init__(*args, **kwargs)
        self.category.choices = [(0, 'Select a category')] + [
            (cat.id, cat.name) for cat in Category.query.all()
        ]
    
    def validate_category(self, category):
        """Ensure category is selected"""
        if category.data == 0:
            raise ValidationError('Please select a category')

class CreateCategoryForm(FlaskForm):
    """Create/edit category form"""
    name = StringField('Category Name', validators=[
        DataRequired(),
        Length(min=2, max=100)
    ])
    description = TextAreaField('Description', validators=[
        Length(max=500)
    ])
    submit = SubmitField('Save Category')
    
    def validate_name(self, name):
        """Check if category name already exists"""
        category = Category.query.filter_by(name=name.data).first()
        if category:
            raise ValidationError('Category already exists')

class CommentForm(FlaskForm):
    """Comment form"""
    content = TextAreaField('Comment', validators=[
        DataRequired(),
        Length(min=2, max=1000, message='Comment must be between 2 and 1000 characters')
    ])
    submit = SubmitField('Post Comment')

class SearchForm(FlaskForm):
    """Search form"""
    query = StringField('Search', validators=[
        DataRequired(),
        Length(min=2, max=100)
    ])
    submit = SubmitField('Search')
