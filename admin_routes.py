from functools import wraps

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from extensions import db
from models import AdminUser, Category, MenuGroup, Order, Product, Setting
from shop_data import get_delivery_fee
from uploads import delete_upload_file, save_upload

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_required(f):
    @wraps(f)
    @login_required
    def wrapped(*args, **kwargs):
        if not isinstance(current_user, AdminUser):
            return redirect(url_for("admin.login"))
        return f(*args, **kwargs)

    return wrapped


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("admin.dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "").strip()
        user = AdminUser.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user, remember=True)
            return redirect(url_for("admin.dashboard"))
        flash("Invalid username or password. Use: dodo / 1234", "error")

    return render_template("admin/login.html")


@admin_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("admin.login"))


@admin_bp.route("/")
@admin_required
def dashboard():
    total_orders = Order.query.count()
    new_orders = Order.query.filter_by(status="new").count()
    total_products = Product.query.filter_by(active=True).count()
    total_categories = Category.query.count()
    recent = Order.query.order_by(Order.created_at.desc()).limit(5).all()
    return render_template(
        "admin/dashboard.html",
        total_orders=total_orders,
        new_orders=new_orders,
        total_products=total_products,
        total_categories=total_categories,
        recent_orders=recent,
    )


@admin_bp.route("/orders")
@admin_required
def orders_list():
    status = request.args.get("status", "")
    q = Order.query.order_by(Order.created_at.desc())
    if status:
        q = q.filter_by(status=status)
    orders = q.all()
    return render_template("admin/orders.html", orders=orders, status_filter=status)


@admin_bp.route("/orders/<int:order_id>")
@admin_required
def order_detail(order_id):
    order = Order.query.get_or_404(order_id)
    return render_template("admin/order_detail.html", order=order)


@admin_bp.route("/orders/<int:order_id>/status", methods=["POST"])
@admin_required
def order_update_status(order_id):
    order = Order.query.get_or_404(order_id)
    status = request.form.get("status", "new")
    if status in ("new", "confirmed", "delivered", "cancelled", "imported"):
        order.status = status
        db.session.commit()
        flash("Order status updated.", "success")
    return redirect(url_for("admin.order_detail", order_id=order_id))


@admin_bp.route("/products")
@admin_required
def products_list():
    products = Product.query.order_by(Product.id.desc()).all()
    return render_template("admin/products.html", products=products)


@admin_bp.route("/products/new", methods=["GET", "POST"])
@admin_required
def product_new():
    categories = Category.query.order_by(Category.name_en).all()
    if request.method == "POST":
        return _save_product(None, categories)
    return render_template("admin/product_form.html", product=None, categories=categories)


@admin_bp.route("/products/<int:product_id>/edit", methods=["GET", "POST"])
@admin_required
def product_edit(product_id):
    product = Product.query.get_or_404(product_id)
    categories = Category.query.order_by(Category.name_en).all()
    if request.method == "POST":
        return _save_product(product, categories)
    return render_template("admin/product_form.html", product=product, categories=categories)


def _apply_image_field(obj, file_key, remove_key, prefix):
    remove = request.form.get(remove_key) == "on"
    current = getattr(obj, "image_url", "") or ""

    if remove and current:
        delete_upload_file(current)
        obj.image_url = ""
        return

    upload = request.files.get(file_key)
    new_url = save_upload(upload, prefix=prefix)
    if new_url:
        if current:
            delete_upload_file(current)
        obj.image_url = new_url


def _set_setting_image(key, file_key, remove_key, prefix):
    row = Setting.query.get(key)
    if not row:
        row = Setting(key=key, value="")
        db.session.add(row)

    remove = request.form.get(remove_key) == "on"
    if remove and row.value:
        delete_upload_file(row.value)
        row.value = ""
        return

    upload = request.files.get(file_key)
    new_url = save_upload(upload, prefix=prefix)
    if new_url:
        delete_upload_file(row.value)
        row.value = new_url


def _save_product(product, categories):
    category_id = request.form.get("category_id", type=int)
    name_en = request.form.get("name_en", "").strip()
    name_ar = request.form.get("name_ar", "").strip()
    price = request.form.get("price", type=float)
    emoji = request.form.get("emoji", "📦").strip() or "📦"
    active = request.form.get("active") == "on"

    if not category_id or not name_en or not name_ar or price is None or price < 0:
        flash("Please fill all required fields.", "error")
        return render_template(
            "admin/product_form.html",
            product=product,
            categories=categories,
            form=request.form,
        )

    if product is None:
        product = Product()
        db.session.add(product)

    product.category_id = category_id
    product.name_en = name_en
    product.name_ar = name_ar
    product.price = price
    product.emoji = emoji
    product.active = active
    db.session.flush()
    _apply_image_field(product, "image", "remove_image", f"product_{product.id}")
    db.session.commit()
    flash("Product saved.", "success")
    return redirect(url_for("admin.products_list"))


@admin_bp.route("/products/<int:product_id>/delete", methods=["POST"])
@admin_required
def product_delete(product_id):
    product = Product.query.get_or_404(product_id)
    product.active = False
    db.session.commit()
    flash("Product hidden from shop.", "success")
    return redirect(url_for("admin.products_list"))


@admin_bp.route("/categories")
@admin_required
def categories_list():
    categories = Category.query.order_by(Category.sort_order, Category.name_en).all()
    groups = MenuGroup.query.order_by(MenuGroup.sort_order).all()
    return render_template("admin/categories.html", categories=categories, groups=groups)


@admin_bp.route("/categories/new", methods=["GET", "POST"])
@admin_required
def category_new():
    groups = MenuGroup.query.order_by(MenuGroup.sort_order).all()
    if request.method == "POST":
        return _save_category(None, groups)
    return render_template("admin/category_form.html", category=None, groups=groups)


@admin_bp.route("/categories/<int:category_id>/edit", methods=["GET", "POST"])
@admin_required
def category_edit(category_id):
    category = Category.query.get_or_404(category_id)
    groups = MenuGroup.query.order_by(MenuGroup.sort_order).all()
    if request.method == "POST":
        return _save_category(category, groups)
    return render_template("admin/category_form.html", category=category, groups=groups)


def _save_category(category, groups):
    key = request.form.get("key", "").strip().lower().replace(" ", "_")
    name_en = request.form.get("name_en", "").strip()
    name_ar = request.form.get("name_ar", "").strip()
    icon = request.form.get("icon", "📦").strip() or "📦"
    menu_group_id = request.form.get("menu_group_id", type=int)
    sort_order = request.form.get("sort_order", type=int, default=0)

    if not key or not name_en or not name_ar or not menu_group_id:
        flash("Please fill all required fields.", "error")
        return render_template(
            "admin/category_form.html",
            category=category,
            groups=groups,
            form=request.form,
        )

    existing = Category.query.filter_by(key=key).first()
    if existing and (category is None or existing.id != category.id):
        flash("Category key already exists.", "error")
        return render_template(
            "admin/category_form.html",
            category=category,
            groups=groups,
            form=request.form,
        )

    if category is None:
        category = Category()
        db.session.add(category)

    category.key = key
    category.name_en = name_en
    category.name_ar = name_ar
    category.icon = icon
    category.menu_group_id = menu_group_id
    category.sort_order = sort_order or 0
    db.session.flush()
    _apply_image_field(category, "image", "remove_image", f"cat_{category.key}")
    db.session.commit()
    flash("Category saved — it now appears on the customer website.", "success")
    return redirect(url_for("admin.categories_list"))


@admin_bp.route("/settings", methods=["GET", "POST"])
@admin_required
def settings():
    if request.method == "POST":
        fee = request.form.get("delivery_fee", "").strip()
        row = Setting.query.get("delivery_fee")
        if row:
            row.value = fee
        else:
            db.session.add(Setting(key="delivery_fee", value=fee))

        _set_setting_image("hero_image", "hero_image", "remove_hero_image", "hero")
        _set_setting_image("promo_best_image", "promo_best_image", "remove_promo_best", "best_sellers")
        _set_setting_image("promo_new_image", "promo_new_image", "remove_promo_new", "new_arrivals")

        db.session.commit()
        flash("Settings saved.", "success")
        return redirect(url_for("admin.settings"))

    settings_map = {s.key: s.value for s in Setting.query.all()}
    return render_template(
        "admin/settings.html",
        settings=settings_map,
        delivery_fee=get_delivery_fee(),
    )
