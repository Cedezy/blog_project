from flask import Blueprint, render_template, redirect, url_for, flash, request, abort, jsonify
from flask_login import login_user, logout_user, login_required, current_user  # type: ignore
from werkzeug.utils import secure_filename
from app import db
from app.models import User, Post, Comment, Category
from app.forms import (RegistrationForm, LoginForm, UpdateProfileForm, 
                       CreatePostForm, CreateCategoryForm, CommentForm, SearchForm)
import os
from datetime import datetime
from sqlalchemy import or_  # type: ignore

# Create blueprints
main_bp = Blueprint('main', __name__)
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')
post_bp = Blueprint('post', __name__, url_prefix='/post')

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'jpg', 'jpeg', 'png', 'gif', 'webp'}

def save_picture(form_picture, upload_type='post'):
    """Save uploaded picture and return filename"""
    filename = secure_filename(form_picture.filename)
    timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S_')
    filename = timestamp + filename
    
    upload_path = os.path.join('app/static/uploads', upload_type)
    os.makedirs(upload_path, exist_ok=True)
    
    filepath = os.path.join(upload_path, filename)
    form_picture.save(filepath)
    # Return only the filename; callers will prefix upload_type where they store/use it
    return filename


# Image upload endpoint for WYSIWYG editor (Quill)
@main_bp.route('/upload-image', methods=['POST'])
@login_required
def upload_image():
    """Accept image upload from editor, save it and return URL"""
    if 'image' not in request.files:
        return jsonify({'success': False, 'error': 'No image part in request'}), 400

    image = request.files['image']
    if image.filename == '':
        return jsonify({'success': False, 'error': 'No selected file'}), 400

    if image and allowed_file(image.filename):
        try:
            filename = save_picture(image, 'posts')  # returns just the filename
            # Build URL to static file under uploads/posts/
            file_url = url_for('static', filename=f'uploads/posts/{filename}')
            return jsonify({'success': True, 'url': file_url}), 201
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500
    else:
        return jsonify({'success': False, 'error': 'File type not allowed'}), 400

def generate_slug(text):
    """Generate URL-friendly slug"""
    import re
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', '-', text)
    return text.strip('-')

# ==================== MAIN ROUTES ====================

@main_bp.route('/')
@main_bp.route('/index')
def index():
    """Home page with paginated posts"""
    page = request.args.get('page', 1, type=int)
    search_form = SearchForm()
    
    posts = Post.query.filter_by(is_published=True).order_by(
        Post.created_at.desc()
    ).paginate(page=page, per_page=10)
    
    categories = Category.query.all()
    
    return render_template('index.html', posts=posts, categories=categories, 
                          search_form=search_form, title='Home')

@main_bp.route('/category/<slug>')
def category(slug):
    """View posts in a specific category"""
    page = request.args.get('page', 1, type=int)
    category = Category.query.filter_by(slug=slug).first_or_404()
    
    posts = Post.query.filter_by(category_id=category.id, is_published=True).order_by(
        Post.created_at.desc()
    ).paginate(page=page, per_page=10)
    
    return render_template('category.html', category=category, posts=posts, title=category.name)

@main_bp.route('/search', methods=['GET', 'POST'])
def search():
    """Search posts"""
    search_form = SearchForm()
    page = request.args.get('page', 1, type=int)
    query = request.args.get('query', '')
    
    if search_form.validate_on_submit():
        return redirect(url_for('main.search', query=search_form.query.data))
    
    posts = Post.query.filter(
        Post.is_published == True,
        or_(
            Post.title.ilike(f'%{query}%'),
            Post.content.ilike(f'%{query}%'),
            Post.excerpt.ilike(f'%{query}%')
        )
    ).order_by(Post.created_at.desc()).paginate(page=page, per_page=10)
    
    return render_template('search.html', posts=posts, query=query, 
                          search_form=search_form, title=f'Search: {query}')

# ==================== AUTHENTICATION ROUTES ====================

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data.lower()
        )
        user.set_password(form.password.data)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! You can now log in.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html', form=form, title='Register')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower()).first()
        
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('main.index'))
        else:
            flash('Invalid email or password', 'danger')
    
    return render_template('auth/login.html', form=form, title='Login')

@auth_bp.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('You have been logged out.', 'success')
    return redirect(url_for('main.index'))

@auth_bp.route('/profile')
@login_required
def profile():
    """View user profile"""
    posts = current_user.posts.order_by(Post.created_at.desc()).all()
    return render_template('auth/profile.html', user=current_user, posts=posts, title='My Profile')

@auth_bp.route('/profile/edit', methods=['GET', 'POST'])
@login_required
def edit_profile():
    """Edit user profile"""
    form = UpdateProfileForm()
    form.user_id = current_user.id
    
    if form.validate_on_submit():
        current_user.username = form.username.data
        current_user.email = form.email.data.lower()
        current_user.bio = form.bio.data
        
        if form.avatar.data:
            filename = save_picture(form.avatar.data, 'avatars')
            # store only the filename; templates use /static/uploads/avatars/{{ user.avatar }}
            current_user.avatar = filename
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('auth.profile'))
    
    elif request.method == 'GET':
        form.username.data = current_user.username
        form.email.data = current_user.email
        form.bio.data = current_user.bio
    
    return render_template('auth/edit_profile.html', form=form, title='Edit Profile')

# ==================== POST ROUTES ====================

@post_bp.route('/<slug>')
def view_post(slug):
    """View individual post"""
    post = Post.query.filter_by(slug=slug).first_or_404()
    
    if not post.is_published and (not current_user.is_authenticated or 
                                   not (post.author_id == current_user.id or current_user.is_admin)):
        abort(403)
    
    post.increment_views()
    page = request.args.get('page', 1, type=int)
    comments = post.comments.order_by(Comment.created_at.desc()).paginate(page=page, per_page=5)
    
    comment_form = CommentForm()
    return render_template('post.html', post=post, comments=comments, 
                          comment_form=comment_form, title=post.title)

@post_bp.route('/<int:post_id>/comment', methods=['POST'])
@login_required
def add_comment(post_id):
    """Add comment to post"""
    post = Post.query.get_or_404(post_id)
    form = CommentForm()
    
    if form.validate_on_submit():
        comment = Comment(
            content=form.content.data,
            post_id=post.id,
            author_id=current_user.id
        )
        db.session.add(comment)
        db.session.commit()
        flash('Comment posted successfully!', 'success')
    
    return redirect(url_for('post.view_post', slug=post.slug))

@post_bp.route('/<int:post_id>/comment/<int:comment_id>/delete', methods=['POST'])
@login_required
def delete_comment(post_id, comment_id):
    """Delete a comment"""
    comment = Comment.query.get_or_404(comment_id)
    post = Post.query.get_or_404(post_id)
    
    if comment.author_id != current_user.id and not current_user.is_admin:
        abort(403)
    
    db.session.delete(comment)
    db.session.commit()
    flash('Comment deleted.', 'success')
    
    return redirect(url_for('post.view_post', slug=post.slug))

# ==================== ADMIN ROUTES ====================

@admin_bp.route('/')
@login_required
def admin_dashboard():
    """Admin dashboard"""
    if not current_user.is_admin:
        abort(403)
    
    total_posts = Post.query.count()
    published_posts = Post.query.filter_by(is_published=True).count()
    total_users = User.query.count()
    total_comments = Comment.query.count()
    
    recent_posts = Post.query.order_by(Post.created_at.desc()).limit(5).all()
    recent_comments = Comment.query.order_by(Comment.created_at.desc()).limit(5).all()
    
    stats = {
        'total_posts': total_posts,
        'published_posts': published_posts,
        'total_users': total_users,
        'total_comments': total_comments
    }
    
    return render_template('admin/dashboard.html', stats=stats, 
                          recent_posts=recent_posts, recent_comments=recent_comments, 
                          title='Admin Dashboard')

@admin_bp.route('/posts')
@login_required
def manage_posts():
    """Manage all posts"""
    if not current_user.is_admin:
        abort(403)
    
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.created_at.desc()).paginate(page=page, per_page=20)
    
    return render_template('admin/manage_posts.html', posts=posts, title='Manage Posts')

@admin_bp.route('/posts/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_post(post_id):
    """Delete a post"""
    if not current_user.is_admin:
        abort(403)
    
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    
    flash('Post deleted successfully.', 'success')
    return redirect(url_for('admin.manage_posts'))

@admin_bp.route('/posts/<int:post_id>/toggle', methods=['POST'])
@login_required
def toggle_post_status(post_id):
    """Toggle post published status"""
    if not current_user.is_admin:
        abort(403)
    
    post = Post.query.get_or_404(post_id)
    post.is_published = not post.is_published
    db.session.commit()
    
    status = 'published' if post.is_published else 'unpublished'
    flash(f'Post {status} successfully.', 'success')
    return redirect(url_for('admin.manage_posts'))

@admin_bp.route('/categories')
@login_required
def manage_categories():
    """Manage categories"""
    if not current_user.is_admin:
        abort(403)
    
    categories = Category.query.all()
    form = CreateCategoryForm()
    
    if form.validate_on_submit():
        category = Category(
            name=form.name.data,
            slug=generate_slug(form.name.data),
            description=form.description.data
        )
        db.session.add(category)
        db.session.commit()
        flash('Category created successfully!', 'success')
        return redirect(url_for('admin.manage_categories'))
    
    return render_template('admin/manage_categories.html', categories=categories, 
                          form=form, title='Manage Categories')

@admin_bp.route('/categories/<int:category_id>/delete', methods=['POST'])
@login_required
def delete_category(category_id):
    """Delete a category"""
    if not current_user.is_admin:
        abort(403)
    
    category = Category.query.get_or_404(category_id)
    
    if category.posts.count() > 0:
        flash('Cannot delete category with posts. Move posts to another category first.', 'danger')
    else:
        db.session.delete(category)
        db.session.commit()
        flash('Category deleted successfully.', 'success')
    
    return redirect(url_for('admin.manage_categories'))

@admin_bp.route('/users')
@login_required
def manage_users():
    """Manage users"""
    if not current_user.is_admin:
        abort(403)
    
    page = request.args.get('page', 1, type=int)
    users = User.query.order_by(User.created_at.desc()).paginate(page=page, per_page=20)
    
    return render_template('admin/manage_users.html', users=users, title='Manage Users')

@admin_bp.route('/users/<int:user_id>/toggle-admin', methods=['POST'])
@login_required
def toggle_admin(user_id):
    """Toggle admin status"""
    if not current_user.is_admin:
        abort(403)
    
    user = User.query.get_or_404(user_id)
    user.is_admin = not user.is_admin
    db.session.commit()
    
    status = 'is now an admin' if user.is_admin else 'is no longer an admin'
    flash(f'{user.username} {status}.', 'success')
    
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/comments')
@login_required
def manage_comments():
    """Manage comments"""
    if not current_user.is_admin:
        abort(403)
    
    page = request.args.get('page', 1, type=int)
    comments = Comment.query.order_by(Comment.created_at.desc()).paginate(page=page, per_page=20)
    
    return render_template('admin/manage_comments.html', comments=comments, title='Manage Comments')

@admin_bp.route('/comments/<int:comment_id>/delete', methods=['POST'])
@login_required
def delete_admin_comment(comment_id):
    """Delete comment from admin panel"""
    if not current_user.is_admin:
        abort(403)
    
    comment = Comment.query.get_or_404(comment_id)
    db.session.delete(comment)
    db.session.commit()
    
    flash('Comment deleted.', 'success')
    return redirect(url_for('admin.manage_comments'))

# ==================== USER POSTS ROUTES ====================

@main_bp.route('/my-posts')
@login_required
def my_posts():
    """View current user's posts"""
    page = request.args.get('page', 1, type=int)
    posts = current_user.posts.order_by(Post.created_at.desc()).paginate(page=page, per_page=10)
    
    return render_template('my_posts.html', posts=posts, title='My Posts')

@main_bp.route('/create-post', methods=['GET', 'POST'])
@login_required
def create_post():
    """Create new blog post"""
    form = CreatePostForm()
    
    if request.method == 'POST':
        print(f"DEBUG: Form validate_on_submit() = {form.validate_on_submit()}")
        print(f"DEBUG: Form errors: {form.errors}")
        print(f"DEBUG: Form data - title: {form.title.data}, category: {form.category.data}, content_len: {len(form.content.data) if form.content.data else 0}")
    
    if form.validate_on_submit():
        featured_image = 'default-post.jpg'
        if form.featured_image.data and allowed_file(form.featured_image.data.filename):
            fname = save_picture(form.featured_image.data, 'posts')
            featured_image = f'posts/{fname}'
        
        post = Post(
            title=form.title.data,
            slug=generate_slug(form.title.data),
            content=form.content.data,
            excerpt=form.excerpt.data,
            featured_image=featured_image,
            is_published=form.is_published.data,
            author_id=current_user.id,
            category_id=form.category.data
        )
        
        db.session.add(post)
        db.session.commit()
        
        flash('Post created successfully!', 'success')
        return redirect(url_for('post.view_post', slug=post.slug))
    
    return render_template('create_post.html', form=form, title='Create Post')

@main_bp.route('/posts/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_post(post_id):
    """Edit existing blog post"""
    post = Post.query.get_or_404(post_id)
    
    if post.author_id != current_user.id and not current_user.is_admin:
        abort(403)
    
    form = CreatePostForm()
    
    if form.validate_on_submit():
        post.title = form.title.data
        post.slug = generate_slug(form.title.data)
        post.content = form.content.data
        post.excerpt = form.excerpt.data
        post.category_id = form.category.data
        post.is_published = form.is_published.data
        
        if form.featured_image.data and allowed_file(form.featured_image.data.filename):
            fname = save_picture(form.featured_image.data, 'posts')
            post.featured_image = f'posts/{fname}'
        
        db.session.commit()
        flash('Post updated successfully!', 'success')
        return redirect(url_for('post.view_post', slug=post.slug))
    
    elif request.method == 'GET':
        form.title.data = post.title
        form.excerpt.data = post.excerpt
        form.content.data = post.content
        form.category.data = post.category_id
        form.is_published.data = post.is_published
    
    return render_template('create_post.html', form=form, post=post, title='Edit Post')

@main_bp.route('/posts/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_user_post(post_id):
    """Delete user's own post"""
    post = Post.query.get_or_404(post_id)
    
    if post.author_id != current_user.id and not current_user.is_admin:
        abort(403)
    
    db.session.delete(post)
    db.session.commit()
    
    flash('Post deleted successfully.', 'success')
    return redirect(url_for('main.my_posts'))
