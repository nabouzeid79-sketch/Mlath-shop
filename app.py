import os
from datetime import datetime, timezone

from flask import Flask, flash, redirect, render_template, request, session, url_for

from admin_routes import admin_bp
from db_init import init_database
from extensions import db, login_manager
from models import AdminUser, Order
from shop_data import (
    category_name,
    get_categories_dict,
    get_categories_for_display,
    get_delivery_fee,
    get_hero_image,
    get_menu_groups_dict,
    get_product_by_id,
    get_products_list,
    get_promo_best_image,
    get_promo_new_image,
    group_name,
    product_name,
)
from translations import get_text

app = Flask(__name__)
app.secret_key = os.environ.get("MALATH_SECRET", "malath-zayti-store-2026")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def get_database_uri():
    url = os.environ.get("DATABASE_URL")
    if url:
        if url.startswith("postgres://"):
            url = url.replace("postgres://", "postgresql://", 1)
        return url
    return "sqlite:///" + os.path.join(BASE_DIR, "malath.db")


app.config["SQLALCHEMY_DATABASE_URI"] = get_database_uri()
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB uploads

db.init_app(app)
login_manager.init_app(app)
app.register_blueprint(admin_bp)


@login_manager.user_loader
def load_user(user_id):
    return AdminUser.query.get(int(user_id))


def current_lang():
    lang = session.get("lang", "en")
    return lang if lang in ("ar", "en") else "en"


def get_category_dict(cat_key):
    cats = get_categories_dict()
    return cats.get(cat_key)


@app.context_processor
def inject_globals():
    lang = current_lang()

    def t(key, **kwargs):
        return get_text(lang, key, **kwargs)

    return {
        "lang": lang,
        "t": t,
        "logo_url": url_for("static", filename="images/malath-logo.png"),
        "categories": get_categories_dict(),
        "shop_categories": get_categories_for_display(),
        "menu_groups": get_menu_groups_dict(),
        "delivery_fee": get_delivery_fee(),
        "hero_image": get_hero_image(),
        "promo_best_image": get_promo_best_image(),
        "promo_new_image": get_promo_new_image(),
        "category_name": lambda k: category_name(k, lang),
        "group_name": lambda k: group_name(k, lang),
        "product_name": lambda p: product_name(p, lang),
    }


@app.route("/set-language/<code>")
def set_language(code):
    if code in ("ar", "en"):
        session["lang"] = code
    return redirect(request.referrer or url_for("home"))


@app.route("/")
def home():
    lang = current_lang()
    return render_template("index.html", products=get_products_list(), lang=lang)


@app.route("/category/<cat_key>")
def category(cat_key):
    cats = get_categories_dict()
    if cat_key not in cats:
        return redirect(url_for("home"))
    lang = current_lang()
    items = [p for p in get_products_list() if p["category"] == cat_key]
    return render_template(
        "category.html",
        cat_key=cat_key,
        cat=cats[cat_key],
        items=items,
        lang=lang,
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/order", methods=["GET", "POST"])
@app.route("/order/<int:product_id>", methods=["GET", "POST"])
def order(product_id=None):
    lang = current_lang()
    product = get_product_by_id(product_id) if product_id else None
    products = get_products_list()
    delivery_fee = get_delivery_fee()

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        phone = request.form.get("phone", "").strip()
        location = request.form.get("location", "").strip()
        notes = request.form.get("notes", "").strip()
        pid = request.form.get("product_id", type=int)
        quantity = request.form.get("quantity", type=int, default=1)

        if not full_name or not phone or not location:
            flash("missing_fields", "error")
            return render_template(
                "order.html",
                product=get_product_by_id(pid) if pid else product,
                products=products,
                lang=lang,
                form=request.form,
                delivery_fee=delivery_fee,
            )

        if quantity < 1:
            quantity = 1

        ordered_product = get_product_by_id(pid) if pid else None
        subtotal = (ordered_product["price"] * quantity) if ordered_product else 0
        total = subtotal + delivery_fee
        order_number = datetime.now().strftime("%Y%m%d%H%M%S")

        db_order = Order(
            order_number=order_number,
            full_name=full_name,
            phone=phone,
            location=location,
            notes=notes,
            product_id=pid,
            product_name=product_name(ordered_product, lang) if ordered_product else None,
            quantity=quantity,
            subtotal=subtotal,
            delivery_fee=delivery_fee,
            total=total,
            status="new",
            created_at=datetime.now(timezone.utc),
        )
        db.session.add(db_order)
        db.session.commit()

        order_data = {
            "id": order_number,
            "full_name": full_name,
            "phone": phone,
            "location": location,
            "notes": notes,
            "product_id": pid,
            "product_name": product_name(ordered_product, lang) if ordered_product else None,
            "quantity": quantity,
            "subtotal": subtotal,
            "delivery_fee": delivery_fee,
            "total": total,
            "created_at": db_order.created_at.isoformat(),
        }
        return render_template("order_success.html", order=order_data, lang=lang)

    return render_template(
        "order.html",
        product=product,
        products=products,
        lang=lang,
        form={},
        delivery_fee=delivery_fee,
    )


with app.app_context():
    admin_user = os.environ.get("ADMIN_USERNAME", "dodo")
    admin_pass = os.environ.get("ADMIN_PASSWORD", "1234")
    init_database(admin_user, admin_pass)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5050))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(debug=debug, host="0.0.0.0", port=port)
