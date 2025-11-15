# 🏁 START HERE - Getting Started Guide

Welcome to your PC Building & Tech Tips Blog! 🎉

This guide will get you up and running in minutes.

---

## ⚡ Super Quick Start (5 minutes)

### Step 1: Open PowerShell
1. Press `Win + X` and select "Windows PowerShell" or "Windows Terminal"
2. Navigate to the project:
```powershell
cd "d:\PC Tech & Tips Blog\blog_project"
```

### Step 2: Create & Activate Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Everything
```powershell
pip install -r requirements.txt
```

### Step 4: Run Setup
```powershell
python setup.py
```
The script will ask you to create an admin account. Enter:
- Username: admin (or your choice)
- Email: admin@example.com (or your email)
- Password: Enter a secure password

### Step 5: Start the Blog
```powershell
python run.py
```

### Step 6: Open Your Browser
```
http://localhost:5000
```

**That's it!** Your blog is now running! 🚀

---

## 🔐 Login Information

After running setup.py, use these credentials to login:
- **Email**: The email you entered during setup
- **Password**: The password you entered during setup

---

## 📝 First Things to Do

1. **Login** - Use your admin credentials
2. **Create a Category** - Go to Admin Panel → Manage Categories
3. **Create a Post** - Click "New Post" in the navigation
4. **Add Comments** - Create an account and comment on posts
5. **Customize** - Modify colors, text, and styling

---

## 📁 Project Location

All files are in:
```
d:\PC Tech & Tips Blog\blog_project
```

Key folders:
- `app/` - Application code
- `app/templates/` - HTML pages
- `app/static/uploads/` - Uploaded images

---

## 🛑 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
```powershell
pip install -r requirements.txt
```

### Issue: "No such table: user"
```powershell
python setup.py
```

### Issue: Port 5000 already in use
1. Close any other Flask apps
2. Or change port in `run.py` (change 5000 to 5001)

### Issue: Cannot find python
Make sure Python is installed. Test with:
```powershell
python --version
```

---

## 📚 Documentation

Read these files for more info:

1. **README.md** - Complete feature list & documentation
2. **SETUP_GUIDE.md** - Detailed installation guide
3. **QUICK_REFERENCE.md** - Developer quick reference
4. **DIRECTORY_STRUCTURE.md** - File structure overview

---

## 🎮 How to Use

### Create a Post
1. Click "New Post" (top navigation)
2. Fill in title, content, category
3. Upload a featured image (optional)
4. Click "Save Post"

### Manage Posts
1. Click your username → "My Posts"
2. See all your posts
3. Edit or delete posts

### Admin Panel
1. Click your username → "Admin Dashboard" (if admin)
2. See statistics
3. Manage posts, users, categories, comments

### Search
1. Use the search bar on homepage
2. Or search form in sidebar

### Browse by Category
1. Click "Categories" in navigation
2. Select a category

---

## 🎨 Customizing Colors

Edit `app/templates/base.html` and find the `<style>` section.

Change these colors:
```css
--primary-color: #2c3e50;    /* Dark Blue */
--secondary-color: #e74c3c;  /* Red */
--accent-color: #3498db;     /* Sky Blue */
```

---

## 🔐 Important Security Tips

For production (before deploying):
1. Change `SECRET_KEY` in `.env`
2. Set `FLASK_ENV=production`
3. Use a proper database (PostgreSQL)
4. Enable HTTPS
5. Change admin password

---

## 📱 Mobile Access

The site works on:
- ✅ Desktop computers
- ✅ Laptops
- ✅ Tablets
- ✅ Mobile phones

All responsive with Bootstrap 5!

---

## 🎯 Default Accounts

After setup, you have:
- **Admin Account** - Full control (you created this)

Create regular user accounts by:
1. Click "Register" on login page
2. Fill in username, email, password
3. Start blogging!

---

## 🚀 Next Steps

1. ✅ Complete Quick Start above
2. ✅ Login to your admin account
3. ✅ Read README.md for full features
4. ✅ Create your first blog post
5. ✅ Customize the colors and content
6. ✅ Invite others to use your blog
7. ✅ Deploy to production (when ready)

---

## 📞 Need Help?

Check these resources:

**In This Project:**
- README.md - Full documentation
- SETUP_GUIDE.md - Installation help
- QUICK_REFERENCE.md - Quick lookup

**External:**
- Flask: https://flask.palletsprojects.com
- Bootstrap: https://getbootstrap.com
- Python: https://python.org

---

## ✨ Features You Have

### For Readers
- ✅ Browse posts
- ✅ Search posts
- ✅ Read comments
- ✅ View by category

### For Writers
- ✅ Create posts
- ✅ Add images
- ✅ Save as draft
- ✅ Publish posts
- ✅ Edit posts
- ✅ Delete posts

### For Admin
- ✅ Manage all posts
- ✅ Manage users
- ✅ Manage categories
- ✅ Moderate comments
- ✅ View statistics

---

## 🎊 Enjoy!

Your blog is ready to use!

Questions? Check the documentation files.
Ready to deploy? See SETUP_GUIDE.md section on production.

Happy blogging! 📝🎉

---

## 💡 Pro Tips

1. **Keyboard Shortcut**: Alt+Tab to switch between browser and editor
2. **Live Reload**: Save a file → Refresh browser to see changes
3. **Test Locally**: Always test features before deploying
4. **Backup Database**: Periodically backup your database
5. **Update Python**: Keep Python and packages updated

---

**Ready?** Run this:
```powershell
python setup.py
python run.py
```

Then visit: **http://localhost:5000**

Enjoy! 🚀
