# PC Building & Tech Tips Blog



## Features

✨ **Core Features:**
- ✅ User authentication (register, login, logout)
- ✅ User profiles with avatars and bio
- ✅ Create, edit, delete blog posts
- ✅ Categorized posts (CPU, GPU, Motherboards, RAM, etc.)
- ✅ Comment system with moderation
- ✅ Full-text search across posts
- ✅ Image uploads for posts and avatars
- ✅ Admin dashboard
- ✅ Admin post management
- ✅ Admin category management
- ✅ Admin user management
- ✅ Admin comment moderation
- ✅ Responsive Bootstrap 5 design
- ✅ Pagination support
- ✅ Draft and published post status

## Project Structure

```
blog_project/
├── app/
│   ├── __init__.py              # Application factory
│   ├── models.py                # Database models
│   ├── forms.py                 # WTForms forms
│   ├── routes.py                # All route blueprints
│   ├── static/
│   │   ├── uploads/
│   │   │   ├── posts/           # Post featured images
│   │   │   └── avatars/         # User profile pictures
│   │   ├── css/                 # Custom CSS
│   │   └── js/                  # Custom JavaScript
│   └── templates/
│       ├── base.html            # Base template
│       ├── index.html           # Homepage
│       ├── post.html            # Single post view
│       ├── create_post.html     # Create/edit post
│       ├── my_posts.html        # User's posts
│       ├── search.html          # Search results
│       ├── category.html        # Category view
│       ├── auth/
│       │   ├── login.html       # Login page
│       │   ├── register.html    # Registration page
│       │   ├── profile.html     # User profile
│       │   └── edit_profile.html # Edit profile
│       └── admin/
│           ├── dashboard.html   # Admin dashboard
│           ├── manage_posts.html
│           ├── manage_users.html
│           ├── manage_categories.html
│           └── manage_comments.html
├── config.py                    # Configuration
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables
└── README.md                    # This file
```

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone or Download the Project
```bash
cd blog_project
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Environment Variables
The `.env` file is already configured. For production, update:
```
SECRET_KEY=your-production-secret-key
FLASK_ENV=production
```

### Step 5: Initialize Database
```bash
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### Step 6: Run the Application
```bash
python run.py
```

The application will start at `http://localhost:5000`

## Usage

### Initial Setup

1. **Access the application**: Open `http://localhost:5000` in your browser

2. **Create an admin account**: 
   ```bash
   python
   >>> from app import create_app, db
   >>> from app.models import User
   >>> app = create_app()
   >>> with app.app_context():
   ...     user = User(username='admin', email='admin@example.com', is_admin=True)
   ...     user.set_password('your_password')
   ...     db.session.add(user)
   ...     db.session.commit()
   >>> exit()
   ```

3. **Login**: Use your admin credentials to log in

### Regular User Features

- **Register**: Create a new account
- **Login**: Access with credentials
- **View Posts**: Browse all published posts
- **Create Posts**: Click "New Post" to create
- **Edit/Delete Posts**: Manage your own posts
- **Leave Comments**: Comment on any post
- **Search**: Find posts by keyword
- **Browse Categories**: View posts by category

### Admin Features

Access admin panel by logging in with admin account.

**Dashboard**: View statistics and recent activity
- **Manage Posts**: Publish/unpublish/delete any post
- **Manage Users**: Toggle user admin status
- **Manage Categories**: Create and delete categories
- **Manage Comments**: Approve/delete comments

## Default Categories

The application comes with pre-configured categories:
- CPU Reviews
- GPU Guides
- Motherboards
- Memory & Storage
- Peripherals
- Cooling Solutions
- Tips & Tricks

## Configuration

Edit `config.py` to customize:

```python
# Posts per page
POSTS_PER_PAGE = 10

# Comments per page
COMMENTS_PER_PAGE = 5

# Maximum file upload size (16MB)
MAX_CONTENT_LENGTH = 16 * 1024 * 1024

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
```

## Database Models

### User Model
- username (unique)
- email (unique)
- password_hash
- is_admin (boolean)
- bio
- avatar
- created_at
- updated_at

### Post Model
- title
- slug (unique)
- content
- excerpt
- featured_image
- views (counter)
- is_published (draft/published)
- author (Foreign Key to User)
- category (Foreign Key to Category)
- created_at
- updated_at

### Category Model
- name (unique)
- slug (unique)
- description
- created_at

### Comment Model
- content
- is_approved
- post (Foreign Key to Post)
- author (Foreign Key to User)
- created_at
- updated_at

## Styling

The application uses **Bootstrap 5** with custom styling:

- **Color Scheme**:
  - Primary: `#2c3e50` (Dark Blue)
  - Secondary: `#e74c3c` (Red)
  - Accent: `#3498db` (Blue)

- **Custom CSS**: See `base.html` `<style>` tag for customization

## Security Features

- Password hashing with Werkzeug
- CSRF protection with Flask-WTF
- SQL injection prevention with SQLAlchemy ORM
- Secure session cookies
- User authentication with Flask-Login
- Admin-only routes with authorization checks

## File Upload Handling

Uploads are stored in:
```
app/static/uploads/
├── posts/        # Featured post images
└── avatars/      # User profile pictures
```

Maximum file size: 16MB
Allowed formats: jpg, jpeg, png, gif, webp

## Development Tips

### Adding a New Feature

1. Update `models.py` if needed
2. Create forms in `forms.py`
3. Add routes in `routes.py`
4. Create templates in `app/templates/`
5. Update `base.html` navigation if needed

### Database Migrations

For production, consider using Flask-Migrate:
```bash
pip install flask-migrate
flask db init
flask db migrate
flask db upgrade
```

## Troubleshooting

### Issue: "No module named 'flask'"
**Solution**: Ensure virtual environment is activated and dependencies installed
```bash
pip install -r requirements.txt
```

### Issue: Database not found
**Solution**: Reinitialize the database
```bash
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### Issue: Upload folder permissions
**Solution**: Ensure `app/static/uploads/` folder exists and is writable
```bash
mkdir -p app/static/uploads/{posts,avatars}
```

## Performance Optimization

For production deployment:

1. **Use a production WSGI server**:
   ```bash
   pip install gunicorn
   gunicorn run:app
   ```

2. **Enable caching** in `config.py`

3. **Use a production database** (PostgreSQL, MySQL)
   ```python
   # In .env
   SQLALCHEMY_DATABASE_URI=postgresql://user:password@localhost/blogdb
   ```

4. **Enable compression** and minification

5. **Use CDN** for static files

## Deployment

### Heroku Deployment
```bash
heroku create your-app-name
git push heroku main
heroku run python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### PythonAnywhere
1. Upload files to PythonAnywhere
2. Set up virtual environment
3. Configure WSGI file
4. Set environment variables
5. Reload web app

## API Endpoints

### Public Routes
- `GET /` - Homepage
- `GET /auth/register` - Registration page
- `GET /auth/login` - Login page
- `GET /category/<slug>` - View category
- `GET /post/<slug>` - View single post
- `GET /search` - Search posts

### Authenticated Routes
- `GET /auth/profile` - View profile
- `GET /auth/profile/edit` - Edit profile
- `GET /create-post` - Create post form
- `GET /posts/<id>/edit` - Edit post form
- `POST /posts/<id>/comment` - Add comment

### Admin Routes
- `GET /admin/` - Admin dashboard
- `GET /admin/posts` - Manage posts
- `GET /admin/users` - Manage users
- `GET /admin/categories` - Manage categories
- `GET /admin/comments` - Manage comments

## Technologies Used

- **Backend**: Flask 2.3+
- **Database**: SQLAlchemy with SQLite (or PostgreSQL/MySQL)
- **Authentication**: Flask-Login
- **Forms**: WTForms with CSRF protection
- **Frontend**: Bootstrap 5
- **File Handling**: Werkzeug
- **Validation**: Email-validator

## Contributing

To add features:
1. Create a new branch
2. Make changes
3. Test thoroughly
4. Submit pull request

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Check Flask documentation
4. Visit Bootstrap documentation

## Future Enhancements

- Email notifications
- Newsletter subscription
- Social media sharing
- Post ratings/likes
- User roles (editor, author)
- Markdown support
- Code highlighting
- Related posts suggestions
- Analytics dashboard
- API for external access

---

**Created**: 2025
**Last Updated**: November 14, 2025
**Version**: 1.0.0
