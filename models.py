from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db


def utcnow():
    return datetime.now(timezone.utc)


class AdminUser(UserMixin, db.Model):
    __tablename__ = "admin_users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(str(password), method="pbkdf2:sha256")

    def check_password(self, password):
        return check_password_hash(self.password_hash, str(password))


class MenuGroup(db.Model):
    __tablename__ = "menu_groups"

    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(80), unique=True, nullable=False)
    name_en = db.Column(db.String(120), nullable=False)
    name_ar = db.Column(db.String(120), nullable=False)
    icon = db.Column(db.String(16), default="✨")
    image_url = db.Column(db.String(500), default="")
    sort_order = db.Column(db.Integer, default=0)

    categories = db.relationship("Category", back_populates="menu_group", lazy="dynamic")


class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(80), unique=True, nullable=False)
    name_en = db.Column(db.String(120), nullable=False)
    name_ar = db.Column(db.String(120), nullable=False)
    icon = db.Column(db.String(16), default="📦")
    image_url = db.Column(db.String(500), default="")
    menu_group_id = db.Column(db.Integer, db.ForeignKey("menu_groups.id"), nullable=False)
    sort_order = db.Column(db.Integer, default=0)

    menu_group = db.relationship("MenuGroup", back_populates="categories")
    products = db.relationship("Product", back_populates="category", lazy="dynamic")


class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=False)
    name_en = db.Column(db.String(200), nullable=False)
    name_ar = db.Column(db.String(200), nullable=False)
    price = db.Column(db.Float, nullable=False, default=0)
    emoji = db.Column(db.String(16), default="📦")
    image_url = db.Column(db.String(500), default="")
    active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    category = db.relationship("Category", back_populates="products")


class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    order_number = db.Column(db.String(32), unique=True, nullable=False)
    full_name = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(300), nullable=False)
    notes = db.Column(db.Text, default="")
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=True)
    product_name = db.Column(db.String(200))
    quantity = db.Column(db.Integer, default=1)
    subtotal = db.Column(db.Float, default=0)
    delivery_fee = db.Column(db.Float, default=0)
    total = db.Column(db.Float, default=0)
    status = db.Column(db.String(20), default="new", nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    product = db.relationship("Product")


class Setting(db.Model):
    __tablename__ = "settings"

    key = db.Column(db.String(80), primary_key=True)
    value = db.Column(db.Text, default="")
