from flask import Flask
from flask_login import LoginManager
from config import config
from app.models import db, User

login_manager = LoginManager()

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    
    # Configure login manager
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Create app context and initialize database
    with app.app_context():
        db.create_all()
    
    # Register blueprints
    from app.routes import main_bp, auth_bp, admin_bp, post_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(post_bp)
    
    # Create default categories if they don't exist
    with app.app_context():
        from app.models import Category
        if Category.query.count() == 0:
            categories = [
                Category(name='CPU Reviews', slug='cpu-reviews', description='Reviews and guides for processors'),
                Category(name='GPU Guides', slug='gpu-guides', description='Graphics card information and benchmarks'),
                Category(name='Motherboards', slug='motherboards', description='Motherboard selection and compatibility'),
                Category(name='Memory & Storage', slug='memory-storage', description='RAM and SSD guides'),
                Category(name='Peripherals', slug='peripherals', description='Keyboards, mice, and monitors'),
                Category(name='Cooling Solutions', slug='cooling', description='CPU and case cooling methods'),
                Category(name='Tips & Tricks', slug='tips-tricks', description='General PC building tips'),
            ]
            for category in categories:
                db.session.add(category)
            db.session.commit()

    # Inject categories into all templates for dynamic navbar/footer
    @app.context_processor
    def inject_nav_categories():
        try:
            from app.models import Category
            cats = Category.query.order_by(Category.name).all()
        except Exception:
            cats = []
        return dict(nav_categories=cats)
    
    return app
