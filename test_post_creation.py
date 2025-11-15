#!/usr/bin/env python3
"""
Test script to verify post creation functionality using Flask test client
"""

from app import create_app, db
from app.models import User, Post, Category
import re

def test_post_creation():
    """Test post creation using Flask test client"""
    app = create_app()
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False  # Disable CSRF for testing
    
    with app.test_client() as client:
        print("=" * 60)
        print("POST CREATION TEST")
        print("=" * 60)
        
        # Get admin user credentials from database
        with app.app_context():
            admin = User.query.filter_by(username='admin').first()
            if not admin:
                print("ERROR: Admin user not found in database")
                return False
            
            admin_email = admin.email
            print(f"\n1. Found admin user: {admin.username} ({admin_email})")
            
            # Try to login as admin
            print(f"\n2. Testing login as admin...")
            login_data = {
                'email': admin_email,
                'password': 'admin123'  # Try common password
            }
            
            response = client.post('/auth/login', data=login_data, follow_redirects=True)
            print(f"   Login response: {response.status_code}")
            
            if 'Login' in response.data.decode() or response.status_code != 200:
                print(f"   WARNING: Login might have failed, trying with different password...")
                # Try another common password
                login_data['password'] = 'password123'
                response = client.post('/auth/login', data=login_data, follow_redirects=True)
                print(f"   Retry response: {response.status_code}")
            
            # Try to access create-post page
            print(f"\n3. Testing access to create-post page...")
            response = client.get('/create-post')
            print(f"   GET /create-post: {response.status_code}")
            
            if response.status_code == 302:
                print(f"   ERROR: Redirected (likely not logged in). Location: {response.location}")
                return False
            
            # Now test post creation
            print(f"\n4. Testing post creation...")
            post_data = {
                'title': 'Test Post from Script',
                'excerpt': 'Test excerpt',
                'content': 'This is a test post content with more than 50 characters required for validation.',
                'category': '1',
                'is_published': 'y',
                'submit': 'Save Post'
            }
            
            print(f"   Submitting form with:")
            print(f"     - title: '{post_data['title']}'")
            print(f"     - category: {post_data['category']}")
            print(f"     - content length: {len(post_data['content'])}")
            
            response = client.post('/create-post', data=post_data, follow_redirects=True)
            print(f"   Response status: {response.status_code}")
            
            if response.status_code == 200:
                response_text = response.data.decode()
                
                # Check if post was created (look for the title in response)
                if 'Test Post from Script' in response_text:
                    print("   SUCCESS: Post found in response!")
                    
                    # Try to find the slug in the URL
                    post = Post.query.filter_by(title='Test Post from Script').first()
                    if post:
                        print(f"   Post created successfully!")
                        print(f"     - ID: {post.id}")
                        print(f"     - Slug: {post.slug}")
                        print(f"     - Author: {post.author_id}")
                        print(f"     - Category: {post.category_id}")
                        return True
                
                elif 'Create New Post' in response_text:
                    print("   ERROR: Still on create-post page")
                    # Try to find validation errors
                    errors = re.findall(r'<div[^>]*feedback[^>]*>([^<]+)<', response_text)
                    if errors:
                        print(f"   Validation errors found:")
                        for error in errors:
                            print(f"     - {error.strip()}")
                
                else:
                    print(f"   Unexpected response")
                    # Print first 500 chars of response for debugging
                    print(f"   Response preview: {response_text[:500]}")
            
            return False

if __name__ == '__main__':
    success = test_post_creation()
    print("\n" + "=" * 60)
    if success:
        print("TEST PASSED!")
    else:
        print("TEST FAILED - See details above")
    print("=" * 60)
