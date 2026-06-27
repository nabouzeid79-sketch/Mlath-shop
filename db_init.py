import json
import os

from extensions import db
from models import AdminUser, Category, MenuGroup, Order, Product, Setting
from data import (
    CATEGORIES,
    DELIVERY_FEE,
    HERO_IMAGE,
    MENU_GROUPS,
    PRODUCTS,
    PROMO_BEST_IMAGE,
    PROMO_NEW_IMAGE,
)

ORDERS_FILE = os.path.join(os.path.dirname(__file__), "orders.json")


def seed_settings():
    defaults = {
        "delivery_fee": str(DELIVERY_FEE),
        "hero_image": HERO_IMAGE,
        "promo_best_image": PROMO_BEST_IMAGE,
        "promo_new_image": PROMO_NEW_IMAGE,
    }
    for key, value in defaults.items():
        if not Setting.query.get(key):
            db.session.add(Setting(key=key, value=value))


def seed_catalog():
    if MenuGroup.query.first():
        return

    group_ids = {}
    for sort_i, (gkey, grp) in enumerate(MENU_GROUPS.items()):
        group = MenuGroup(
            key=gkey,
            name_en=grp["name_en"],
            name_ar=grp["name_ar"],
            icon=grp.get("icon", "✨"),
            image_url=grp.get("img", ""),
            sort_order=sort_i,
        )
        db.session.add(group)
        db.session.flush()
        group_ids[gkey] = group.id

    cat_to_group = {}
    for gkey, grp in MENU_GROUPS.items():
        for cat_key in grp["cats"]:
            cat_to_group[cat_key] = group_ids[gkey]

    for sort_i, (cat_key, cat) in enumerate(CATEGORIES.items()):
        db.session.add(
            Category(
                key=cat_key,
                name_en=cat["name_en"],
                name_ar=cat["name_ar"],
                icon=cat.get("icon", "📦"),
                menu_group_id=cat_to_group.get(cat_key, list(group_ids.values())[0]),
                sort_order=sort_i,
            )
        )
    db.session.flush()

    cat_ids = {c.key: c.id for c in Category.query.all()}
    for p in PRODUCTS:
        db.session.add(
            Product(
                id=p["id"],
                category_id=cat_ids[p["category"]],
                name_en=p["name_en"],
                name_ar=p["name_ar"],
                price=p["price"],
                emoji=p.get("emoji", "📦"),
                active=True,
            )
        )


def import_orders_json():
    if not os.path.isfile(ORDERS_FILE):
        return

    with open(ORDERS_FILE, encoding="utf-8") as f:
        old_orders = json.load(f)

    existing = {o.order_number for o in Order.query.all()}
    for o in old_orders:
        order_number = str(o.get("id", ""))
        if not order_number or order_number in existing:
            continue

        created = o.get("created_at")
        try:
            from datetime import datetime

            created_at = datetime.fromisoformat(created) if created else None
        except ValueError:
            created_at = None

        db.session.add(
            Order(
                order_number=order_number,
                full_name=o.get("full_name", ""),
                phone=o.get("phone", ""),
                location=o.get("location", ""),
                notes=o.get("notes", ""),
                product_id=o.get("product_id"),
                product_name=o.get("product_name"),
                quantity=o.get("quantity", 1),
                subtotal=o.get("subtotal", 0),
                delivery_fee=o.get("delivery_fee", 0),
                total=o.get("total", 0),
                status="imported",
                created_at=created_at,
            )
        )


def reset_admin_user(username, password):
    """Remove all admin accounts and create one fresh login."""
    username = username.strip().lower()
    AdminUser.query.delete()
    db.session.flush()
    admin = AdminUser(username=username)
    admin.set_password(password)
    db.session.add(admin)


def seed_admin(username, password):
    username = username.strip().lower()
    admin = AdminUser.query.filter_by(username=username).first()
    if not admin:
        admin = AdminUser(username=username)
        db.session.add(admin)
    admin.set_password(password)


def migrate_schema():
    """Add new columns to existing SQLite database."""
    from sqlalchemy import inspect, text

    insp = inspect(db.engine)
    if "products" in insp.get_table_names():
        cols = {c["name"] for c in insp.get_columns("products")}
        if "image_url" not in cols:
            db.session.execute(text("ALTER TABLE products ADD COLUMN image_url VARCHAR(500) DEFAULT ''"))
    if "categories" in insp.get_table_names():
        cols = {c["name"] for c in insp.get_columns("categories")}
        if "image_url" not in cols:
            db.session.execute(text("ALTER TABLE categories ADD COLUMN image_url VARCHAR(500) DEFAULT ''"))


def init_database(admin_username="dodo", admin_password="1234"):
    db.create_all()
    migrate_schema()
    seed_settings()
    seed_catalog()
    import_orders_json()
    seed_admin(admin_username, admin_password)
    db.session.commit()
