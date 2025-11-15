from app import create_app
from app.models import User
from app import db

app = create_app()
with app.app_context():
    users = User.query.all()
    updated = 0
    for u in users:
        if u.avatar and '/' in u.avatar:
            new = u.avatar.split('/')[-1]
            if new != u.avatar:
                print('Updating', u.username, '->', new)
                u.avatar = new
                updated += 1
    if updated:
        db.session.commit()
    print('Done. Updated', updated, 'users')
