"""Read shop catalog and settings from the database."""

from models import Category, MenuGroup, Product, Setting


def get_setting(key, default=""):
    row = Setting.query.get(key)
    return row.value if row else default


def get_delivery_fee():
    try:
        return float(get_setting("delivery_fee", "5.0"))
    except ValueError:
        return 5.0


def get_hero_image():
    return get_setting(
        "hero_image",
        "https://images.unsplash.com/photo-1616046229476-836627431c86?w=900&q=80&auto=format&fit=crop",
    )


def get_promo_best_image():
    return get_setting(
        "promo_best_image",
        "https://images.unsplash.com/photo-1602607890207-05787a629644?w=400&q=80&auto=format&fit=crop",
    )


def get_promo_new_image():
    return get_setting(
        "promo_new_image",
        "https://images.unsplash.com/photo-1578749552332-15f473d964c9?w=400&q=80&auto=format&fit=crop",
    )


def get_categories_for_display():
    """All categories for shop navigation (circles, links)."""
    cats = Category.query.order_by(Category.sort_order, Category.name_en).all()
    return [
        {
            "key": c.key,
            "icon": c.icon,
            "name_en": c.name_en,
            "name_ar": c.name_ar,
            "image_url": c.image_url or c.menu_group.image_url if c.menu_group else "",
            "category_image": c.image_url or "",
        }
        for c in cats
    ]


def get_categories_dict():
    cats = Category.query.order_by(Category.sort_order, Category.name_en).all()
    return {
        c.key: {"name_en": c.name_en, "name_ar": c.name_ar, "icon": c.icon}
        for c in cats
    }


def get_menu_groups_dict():
    groups = MenuGroup.query.order_by(MenuGroup.sort_order, MenuGroup.name_en).all()
    result = {}
    for g in groups:
        cat_keys = [
            c.key
            for c in g.categories.order_by(Category.sort_order, Category.name_en)
        ]
        result[g.key] = {
            "name_en": g.name_en,
            "name_ar": g.name_ar,
            "icon": g.icon,
            "img": g.image_url,
            "cats": cat_keys,
        }
    return result


def product_to_dict(product):
    return {
        "id": product.id,
        "category": product.category.key,
        "name_en": product.name_en,
        "name_ar": product.name_ar,
        "price": product.price,
        "emoji": product.emoji,
        "image_url": product.image_url or "",
    }


def get_products_list(active_only=True):
    q = Product.query.join(Category).order_by(Product.id)
    if active_only:
        q = q.filter(Product.active.is_(True))
    return [product_to_dict(p) for p in q.all()]


def get_product_by_id(product_id):
    product = Product.query.get(product_id)
    return product_to_dict(product) if product else None


def get_product_model(product_id):
    return Product.query.get(product_id)


def category_name(cat_key, lang):
    cat = Category.query.filter_by(key=cat_key).first()
    if not cat:
        return cat_key
    return cat.name_en if lang == "en" else cat.name_ar


def product_name(product, lang):
    if isinstance(product, dict):
        return product["name_en"] if lang == "en" else product["name_ar"]
    return product.name_en if lang == "en" else product.name_ar


def group_name(group_key, lang):
    grp = MenuGroup.query.filter_by(key=group_key).first()
    if not grp:
        return group_key
    return grp.name_en if lang == "en" else grp.name_ar
