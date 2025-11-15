# 🚀 Complete Installation & Setup Guide

## Quick Start (Recommended)

### 1. Navigate to Project Directory
```bash
cd "d:\PC Tech & Tips Blog\blog_project"
```

### 2. Create Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Setup Script
The easiest way to set up the database and create an admin user:

```bash
python setup.py
```

This script will:
- ✅ Initialize the database
- ✅ Create default categories
- ✅ Create upload folders
- ✅ Create an admin user (interactive prompt)

### 5. Start the Application
```bash
python run.py
```

The blog will be available at: **http://localhost:5000**

---

## Manual Setup (Alternative)

If you prefer manual setup without the script:

### Step 1: Virtual Environment
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate # macOS/Linux
```

### Step 2: Install Requirements
```bash
pip install -r requirements.txt
```

### Step 3: Initialize Database
```bash
python
```

In the Python shell:
```python
from app import create_app, db
from app.models import User, Category

app = create_app()

# Create all tables
with app.app_context():
    db.create_all()
    
    # Create default categories
    categories = [
        Category(name='CPU Reviews', slug='cpu-reviews', description='Reviews and guides for processors'),
        Category(name='GPU Guides', slug='gpu-guides', description='Graphics card information and benchmarks'),
        Category(name='Motherboards', slug='motherboards', description='Motherboard selection and compatibility'),
        Category(name='Memory & Storage', slug='memory-storage', description='RAM and SSD guides'),
        Category(name='Peripherals', slug='peripherals', description='Keyboards, mice, and monitors'),
        Category(name='Cooling Solutions', slug='cooling', description='CPU and case cooling methods'),
        Category(name='Tips & Tricks', slug='tips-tricks', description='General PC building tips'),
    ]
    
    for cat in categories:
        db.session.add(cat)
    
    db.session.commit()
    print("✅ Categories created")
    
    # Create admin user
    admin = User(username='admin', email='admin@example.com', is_admin=True)
    admin.set_password('admin123')  # Change this!
    db.session.add(admin)
    db.session.commit()
    print("✅ Admin user created")

exit()
```

### Step 4: Run Application
```bash
python run.py
```

---

## First Login & Configuration

### 1. Login to Admin Panel
- URL: http://localhost:5000/auth/login
- Email: `admin@example.com`
- Password: `admin123` (or whatever you set)

### 2. Access Admin Dashboard
After logging in, click your username in the top-right corner and select "Admin Dashboard"

### 3. Create Sample Content
- **Add Categories**: Go to "Manage Categories" to create more
- **Create Posts**: Use "New Post" to create blog posts
- **Invite Users**: Share registration link with others

---

## Project Structure Overview

```
blog_project/
├── app/                          # Main application package
│   ├── __init__.py              # Flask app factory
│   ├── models.py                # Database models (User, Post, Comment, Category)
│   ├── forms.py                 # All WTForms forms
│   ├── routes.py                # All route blueprints
│   ├── static/                  # Static files
│   │   ├── uploads/
│   │   │   ├── posts/          # Featured post images
│   │   │   └── avatars/        # User profile pictures
│   │   ├── css/                # Custom CSS files
│   │   └── js/                 # Custom JavaScript
│   └── templates/              # HTML templates
│       ├── base.html           # Master template
│       ├── index.html          # Homepage
│       ├── post.html           # Individual post view
│       ├── create_post.html    # Post creation/editing
│       ├── my_posts.html       # User's posts
│       ├── search.html         # Search results
│       ├── category.html       # Category view
│       ├── auth/               # Authentication pages
│       │   ├── login.html
│       │   ├── register.html
│       │   ├── profile.html
│       │   └── edit_profile.html
│       └── admin/              # Admin pages
│           ├── dashboard.html
│           ├── manage_posts.html
│           ├── manage_users.html
│           ├── manage_categories.html
│           └── manage_comments.html
├── config.py                   # Application configuration
├── run.py                      # Entry point (python run.py)
├── setup.py                    # Initial setup script
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
├── .gitignore                  # Git ignore file
└── README.md                   # Full documentation
```

---

## Key Features Explained

### 📝 Blog Posts
- Create, edit, delete posts
- Draft or publish directly
- Add featured images
- Categorize posts
- Automatic slug generation
- View counter
- Comment system

### 👥 User Management
- Registration with email validation
- User profiles with avatars
- Bio/about section
- Password hashing with Werkzeug
- Profile editing

### 💬 Comments
- Leave comments on posts
- Nested thread support
- Admin moderation
- Delete own comments
- Timestamp tracking

### 🔍 Search & Discovery
- Full-text search across posts
- Browse by category
- Paginated listings
- Related posts sidebar
- Recent posts widget

### 🛡️ Admin Features
- Dashboard with statistics
- Post management (publish/unpublish/delete)
- User management
- Category management
- Comment moderation
- View analytics (views count)

### 🎨 Design
- Bootstrap 5 responsive framework
- Mobile-friendly
- Dark-themed navigation
- Modern card layouts
- Custom color scheme

---

## Configuration

### Environment Variables (.env)
```
FLASK_ENV=development          # development or production
FLASK_DEBUG=1                  # 1 for debug mode, 0 for production
SECRET_KEY=your-secret-key     # Change in production!
DATABASE_URL=sqlite:///blog.db # Database connection
```

### Application Config (config.py)
```python
POSTS_PER_PAGE = 10           # Posts per page
COMMENTS_PER_PAGE = 5         # Comments per page
MAX_CONTENT_LENGTH = 16MB     # Max upload size
ALLOWED_EXTENSIONS = {png, jpg, jpeg, gif, webp}
```

---

## Database Schema

### User Table
```
- id (Primary Key)
- username (Unique)
- email (Unique)
- password_hash
- is_admin
- bio
- avatar
- created_at
- updated_at
```

### Post Table
```
- id (Primary Key)
- title
- slug (Unique)
- content
- excerpt
- featured_image
- views
- is_published
- author_id (Foreign Key → User)
- category_id (Foreign Key → Category)
- created_at
- updated_at
```

### Category Table
```
- id (Primary Key)
- name (Unique)
- slug (Unique)
- description
- created_at
```

### Comment Table
```
- id (Primary Key)
- content
- is_approved
- post_id (Foreign Key → Post)
- author_id (Foreign Key → User)
- created_at
- updated_at
```

---

## Common Tasks

### Create a New User Programmatically
```python
from app import create_app, db
from app.models import User

app = create_app()

with app.app_context():
    user = User(
        username='newuser',
        email='user@example.com'
    )
    user.set_password('secure_password')
    db.session.add(user)
    db.session.commit()
    print("User created!")
```

### Create a Sample Post
```python
from app import create_app, db
from app.models import Post, Category, User

app = create_app()

with app.app_context():
    author = User.query.filter_by(username='admin').first()
    category = Category.query.filter_by(slug='cpu-reviews').first()
    
    post = Post(
        title='Intel i9 vs AMD Ryzen Review',
        slug='intel-i9-vs-amd-ryzen',
        content='Your detailed review here...',
        excerpt='Quick summary...',
        author_id=author.id,
        category_id=category.id,
        is_published=True
    )
    db.session.add(post)
    db.session.commit()
    print("Post created!")
```

### Reset Database
```bash
# Windows
del app/blog.db
python setup.py

# macOS/Linux
rm app/blog.db
python setup.py
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "No such table: user"
**Solution:** Database not initialized
```bash
python setup.py
```

### Issue: Port 5000 already in use
**Solution:** Change port in `run.py`
```python
app.run(debug=True, port=5001)  # Use different port
```

### Issue: Image uploads not working
**Solution:** Create upload directories
```bash
mkdir -p app/static/uploads/posts
mkdir -p app/static/uploads/avatars
```

### Issue: Upload folder not found error
**Solution:** Ensure `app/static/uploads/` exists
```bash
python -c "import os; os.makedirs('app/static/uploads/posts', exist_ok=True); os.makedirs('app/static/uploads/avatars', exist_ok=True)"
```

---

## Security Checklist

Before deploying to production:

- [ ] Change `SECRET_KEY` in `.env`
- [ ] Set `FLASK_ENV=production`
- [ ] Set `FLASK_DEBUG=0`
- [ ] Use a production database (PostgreSQL/MySQL)
- [ ] Set `SESSION_COOKIE_SECURE=True`
- [ ] Enable HTTPS
- [ ] Change default admin password
- [ ] Set strong `SECRET_KEY`
- [ ] Use environment variables for all secrets
- [ ] Enable rate limiting
- [ ] Add CORS if needed
- [ ] Keep dependencies updated

---

## Production Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Using Heroku
```bash
heroku create your-app-name
git push heroku main
```

### Using Docker
Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "run:app"]
```

---

## Useful Commands

```bash
# Activate virtual environment
.\venv\Scripts\activate

# Install packages
pip install -r requirements.txt

# Run setup
python setup.py

# Run application
python run.py

# Open Python shell
python

# Deactivate virtual environment
deactivate

# Update requirements
pip freeze > requirements.txt
```

---

## Getting Help

1. Check `README.md` for full documentation
2. Review code comments in source files
3. Check Flask documentation: https://flask.palletsprojects.com
4. Bootstrap documentation: https://getbootstrap.com
5. SQLAlchemy docs: https://docs.sqlalchemy.org

---

## Next Steps

1. ✅ Run `python setup.py`
2. ✅ Start the app with `python run.py`
3. ✅ Login to admin panel
4. ✅ Create some sample posts
5. ✅ Test all features
6. ✅ Customize colors and styling
7. ✅ Deploy to production!

Enjoy your PC Tech Tips Blog! 🎉
