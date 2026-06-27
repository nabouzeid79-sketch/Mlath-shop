"""Reset admin login. Run: python set_admin.py"""
from app import app
from db_init import reset_admin_user
from extensions import db

if __name__ == "__main__":
    with app.app_context():
        reset_admin_user("dodo", "1234")
        db.session.commit()
        print("OK — login: dodo / 1234")
