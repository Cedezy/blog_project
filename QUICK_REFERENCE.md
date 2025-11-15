# 📚 Quick Reference Guide

## File Structure Summary

```
blog_project/
├── app/
│   ├── __init__.py          ← Application factory & initialization
│   ├── models.py            ← Database models (4 models: User, Post, Category, Comment)
│   ├── forms.py             ← WTForms (registration, login, post creation, etc.)
│   ├── routes.py            ← All routes (main, auth, admin, posts)
│   ├── static/
│   │   └── uploads/         ← User uploads (posts/, avatars/)
│   └── templates/           ← HTML files
│       ├── base.html        ← Master template with Bootstrap 5
│       ├── index.html       ← Homepage with posts
│       ├── post.html        ← Single post view with comments
│       ├── create_post.html ← Post creation/editing
│       ├── my_posts.html    ← User's posts list
│       ├── search.html      ← Search results
│       ├── category.html    ← Category view
│       ├── auth/            ← Authentication templates
│       │   ├── login.html
│       │   ├── register.html
│       │   ├── profile.html
│       │   └── edit_profile.html
│       └── admin/           ← Admin templates
│           ├── dashboard.html
│           ├── manage_posts.html
│           ├── manage_users.html
│           ├── manage_categories.html
│           └── manage_comments.html
├── config.py                ← Flask configuration
├── run.py                   ← Application entry point
├── setup.py                 ← Setup wizard
├── requirements.txt         ← Dependencies
├── .env                     ← Environment variables
├── .gitignore               ← Git ignore rules
├── README.md                ← Full documentation
└── SETUP_GUIDE.md           ← Installation guide (this file)
```

---

## Installation Checklist

- [ ] Open PowerShell/CMD in project folder
- [ ] Create virtual environment: `python -m venv venv`
- [ ] Activate: `.\venv\Scripts\activate`
- [ ] Install deps: `pip install -r requirements.txt`
- [ ] Run setup: `python setup.py`
- [ ] Start app: `python run.py`
- [ ] Open browser: `http://localhost:5000`

---

## Database Models at a Glance

### User
```python
id, username, email, password_hash, is_admin, bio, avatar, created_at, updated_at
```

### Post
```python
id, title, slug, content, excerpt, featured_image, views, is_published
author_id (→ User), category_id (→ Category), created_at, updated_at
```

### Category
```python
id, name, slug, description, created_at
```

### Comment
```python
id, content, is_approved, post_id (→ Post), author_id (→ User), created_at, updated_at
```

---

## Key Routes Map

### Public Routes
```
GET  /                           → Homepage (index.html)
GET  /category/<slug>            → Category view (category.html)
GET  /post/<slug>                → Single post (post.html)
GET  /search                     → Search results (search.html)
GET  /auth/register              → Register page (register.html)
GET  /auth/login                 → Login page (login.html)
```

### Authenticated Routes
```
GET  /auth/profile               → User profile (profile.html)
GET  /auth/profile/edit          → Edit profile (edit_profile.html)
GET  /auth/logout                → Logout
GET  /my-posts                   → User's posts (my_posts.html)
GET  /create-post                → Create post form (create_post.html)
POST /create-post                → Create post (save to DB)
GET  /posts/<id>/edit            → Edit post form (create_post.html)
POST /posts/<id>/edit            → Update post (save to DB)
POST /posts/<id>/delete          → Delete post
POST /post/<id>/comment          → Add comment
POST /post/<id>/comment/<id>/delete → Delete comment
```

### Admin Routes (is_admin=True required)
```
GET  /admin/                     → Admin dashboard (dashboard.html)
GET  /admin/posts                → Manage posts (manage_posts.html)
POST /admin/posts/<id>/delete    → Delete post
POST /admin/posts/<id>/toggle    → Toggle publish status
GET  /admin/categories           → Manage categories (manage_categories.html)
POST /admin/categories/<id>/delete → Delete category
GET  /admin/users                → Manage users (manage_users.html)
POST /admin/users/<id>/toggle-admin → Toggle admin status
GET  /admin/comments             → Manage comments (manage_comments.html)
POST /admin/comments/<id>/delete → Delete comment
```

---

## Default Categories

Automatically created on first setup:

1. **CPU Reviews** - Processor reviews and comparisons
2. **GPU Guides** - Graphics card information
3. **Motherboards** - Motherboard selection and compatibility
4. **Memory & Storage** - RAM and SSD guides
5. **Peripherals** - Keyboards, mice, monitors
6. **Cooling Solutions** - CPU and case cooling
7. **Tips & Tricks** - General PC building tips

---

## Forms Available

| Form Name | Purpose | Fields |
|-----------|---------|--------|
| RegistrationForm | User signup | username, email, password, confirm_password |
| LoginForm | User login | email, password, remember_me |
| UpdateProfileForm | Edit profile | username, email, bio, avatar |
| CreatePostForm | Create/edit post | title, excerpt, content, category, featured_image, is_published |
| CreateCategoryForm | Create category | name, description |
| CommentForm | Add comment | content |
| SearchForm | Search posts | query |

---

## Color Scheme

```css
Primary Color:    #2c3e50 (Dark Blue) - Main headings, buttons
Secondary Color:  #e74c3c (Red) - Highlights, badges
Accent Color:     #3498db (Sky Blue) - Links, highlights
Light Gray:       #ecf0f1 (Background)
Dark Gray:        #34495e (Text)
```

---

## Image Upload Specifications

| Type | Location | Max Size | Format |
|------|----------|----------|--------|
| Post Featured | `/uploads/posts/` | 16MB | jpg, jpeg, png, gif, webp |
| User Avatar | `/uploads/avatars/` | 16MB | jpg, jpeg, png, gif, webp |

---

## Common Python Commands

```python
# Import everything needed
from app import create_app, db
from app.models import User, Post, Comment, Category

# Create app context
app = create_app()
with app.app_context():
    # Your code here
    pass

# Query examples
users = User.query.all()
admin = User.query.filter_by(username='admin').first()
posts = Post.query.filter_by(is_published=True).all()
comments = Comment.query.filter_by(is_approved=True).all()

# Create objects
user = User(username='bob', email='bob@example.com')
user.set_password('password123')
db.session.add(user)
db.session.commit()

# Update objects
user.bio = 'New bio'
db.session.commit()

# Delete objects
db.session.delete(user)
db.session.commit()
```

---

## Debugging Tips

```python
# Print queries
from app.models import User
print(User.query.all())

# Check object attributes
user = User.query.first()
print(f"Username: {user.username}, Email: {user.email}")

# Count records
print(f"Total users: {User.query.count()}")

# Check relationships
post = Post.query.first()
print(f"Author: {post.author.username}")
print(f"Category: {post.category.name}")
print(f"Comments: {post.comments.count()}")
```

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError | `pip install -r requirements.txt` |
| No such table | `python setup.py` |
| Upload fails | `mkdir -p app/static/uploads/{posts,avatars}` |
| Port in use | Change port in `run.py` |
| Database locked | Delete `app/blog.db` and run `python setup.py` |
| Permission denied | Run cmd/PowerShell as admin |

---

## Performance Optimization Tips

1. **Add database indexes** for frequently searched fields
2. **Use pagination** (already implemented)
3. **Cache static files** with CDN
4. **Use production DB** (PostgreSQL instead of SQLite)
5. **Compress CSS/JS** for frontend
6. **Use lazy loading** for images
7. **Implement session caching**

---

## File Purposes

| File | Purpose |
|------|---------|
| `run.py` | Entry point - run with `python run.py` |
| `setup.py` | Setup wizard - creates DB & admin user |
| `config.py` | Flask configuration (debug, database, upload settings) |
| `app/__init__.py` | Flask app factory, creates & configures app |
| `app/models.py` | Database models (User, Post, Comment, Category) |
| `app/forms.py` | WTForms definitions & validators |
| `app/routes.py` | All route handlers (blueprints) |
| `requirements.txt` | Python package dependencies |
| `.env` | Environment variables (SECRET_KEY, DATABASE_URL) |
| `.gitignore` | Files to ignore in git |
| `README.md` | Full project documentation |
| `SETUP_GUIDE.md` | Installation instructions |

---

## Customization Ideas

- [ ] Change primary color in `base.html` `<style>` section
- [ ] Add more categories in `setup.py`
- [ ] Modify pagination limits in `config.py`
- [ ] Add more form fields in `forms.py`
- [ ] Create custom templates for specific pages
- [ ] Add email notifications
- [ ] Implement post ratings
- [ ] Add social media sharing
- [ ] Create API endpoints
- [ ] Add sitemap for SEO

---

## Deployment Checklist

- [ ] Change `SECRET_KEY` in `.env`
- [ ] Set `FLASK_ENV=production`
- [ ] Use PostgreSQL or MySQL (not SQLite)
- [ ] Enable HTTPS/SSL
- [ ] Set up email service
- [ ] Configure CDN for static files
- [ ] Add database backups
- [ ] Set up monitoring
- [ ] Use Gunicorn + Nginx/Apache
- [ ] Enable caching headers
- [ ] Set up CI/CD pipeline

---

## Support & Resources

- **Flask Docs**: https://flask.palletsprojects.com
- **Bootstrap 5**: https://getbootstrap.com
- **SQLAlchemy**: https://docs.sqlalchemy.org
- **WTForms**: https://wtforms.readthedocs.io

---

**Last Updated**: November 14, 2025
**Version**: 1.0.0
