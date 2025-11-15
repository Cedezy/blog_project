#!/usr/bin/env python
"""
Quick setup script for PC Tech Tips Blog
Run this once to initialize the database and create an admin user
"""

import os
import sys
from app import create_app, db
from app.models import User, Category

def init_database():
    """Initialize the database"""
    print("📦 Initializing database...")
    app = create_app()
    
    with app.app_context():
        # Create tables
        db.create_all()
        print("✅ Database tables created")
        
        # Check if categories exist
        if Category.query.count() == 0:
            print("📝 Creating default categories...")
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
            print("✅ Default categories created")

def create_admin_user():
    """Create an admin user"""
    print("\n👤 Create Admin User")
    print("-" * 40)
    
    app = create_app()
    
    with app.app_context():
        # Check if admin exists
        admin = User.query.filter_by(username='admin').first()
        if admin:
            print("⚠️  Admin user already exists!")
            return
        
        username = input("Username (default: admin): ").strip() or "admin"
        email = input("Email: ").strip()
        password = input("Password: ").strip()
        
        if not email or not password:
            print("❌ Email and password are required!")
            return
        
        user = User(
            username=username,
            email=email,
            is_admin=True
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        print(f"✅ Admin user '{username}' created successfully!")

def create_upload_folders():
    """Create upload folders"""
    print("\n📁 Creating upload folders...")
    
    folders = [
        'app/static/uploads',
        'app/static/uploads/posts',
        'app/static/uploads/avatars'
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
    
    print("✅ Upload folders ready")

def main():
    """Main setup function"""
    print("\n" + "="*50)
    print("🖥️  PC Building & Tech Tips Blog - Setup")
    print("="*50 + "\n")
    
    try:
        # Create upload folders
        create_upload_folders()
        
        # Initialize database
        init_database()
        
        # Create admin user
        create_admin_user()
        
        print("\n" + "="*50)
        print("✅ Setup Complete!")
        print("="*50)
        print("\n🚀 You can now run the application with:")
        print("   python run.py")
        print("\n📝 Access the admin panel after logging in")
        print("="*50 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during setup: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
