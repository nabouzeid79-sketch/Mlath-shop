# English first — Arabic is the translation layer

TEXT = {
    "brand": {"en": "MALATH", "ar": "ملاث"},
    "brand_sub": {"en": "HOME | DECOR", "ar": "منزل | ديكور"},
    "brand_est": {"en": "est. 2026", "ar": "تأسس ٢٠٢٦"},
    "meta_desc": {"en": "Malath — Home & kitchen decor", "ar": "ملاث — ديكور المنزل والمطبخ"},
    "announce_delivery": {
        "en": "WE HAVE DELIVERY ALL OVER LEBANON!",
        "ar": "نوصل لجميع أنحاء لبنان!",
    },
    "announce_2": {"en": "Delivery everywhere — $5 flat rate", "ar": "توصيل لجميع المناطق — 5$"},
    "announce_3": {
        "en": "Decor · Kitchen wear · Storage · Handmade mugs · Trays",
        "ar": "ديكور · أدوات مطبخ · تخزين · أكواب يدوية · صواني",
    },
    "nav_home": {"en": "Home", "ar": "الرئيسية"},
    "nav_new": {"en": "New Arrivals", "ar": "وصل حديثاً"},
    "nav_shop": {"en": "Shop", "ar": "تسوق"},
    "nav_best": {"en": "Best Sellers", "ar": "الأكثر مبيعاً"},
    "nav_categories": {"en": "Categories", "ar": "أقسام"},
    "nav_cart": {"en": "Cart", "ar": "السلة"},
    "nav_about": {"en": "About Us", "ar": "من نحن"},
    "nav_contact": {"en": "Contact", "ar": "تواصل"},
    "nav_about_short": {"en": "About", "ar": "من نحن"},
    "nav_contact_short": {"en": "Contact", "ar": "تواصل"},
    "search_placeholder": {
        "en": "Search for products, brands, categories...",
        "ar": "ابحث عن منتجات، ماركات، أقسام...",
    },
    "hero_title": {
        "en": "Timeless pieces for a beautiful home.",
        "ar": "قطع خالدة لمنزل جميل.",
    },
    "shop_now": {"en": "Shop Now", "ar": "تسوق الآن"},
    "shop_now_arrow": {"en": "Shop now →", "ar": "تسوق ←"},
    "best_sellers": {"en": "Best Sellers", "ar": "الأكثر مبيعاً"},
    "new_arrivals": {"en": "New Arrivals", "ar": "وصل حديثاً"},
    "sale_title": {"en": "OPENING SALE", "ar": "افتتاحية"},
    "sale_sub": {"en": "10% off selected items", "ar": "خصم ١٠٪ على منتجات مختارة"},
    "ready_to_ship": {"en": "✨ Ready to ship ✨", "ar": "✨ جاهز للشحن ✨"},
    "filter_sort": {"en": "Filter and sort", "ar": "تصفية وترتيب"},
    "filter": {"en": "Filter", "ar": "تصفية"},
    "products": {"en": "products", "ar": "منتج"},
    "product": {"en": "product", "ar": "منتج"},
    "all": {"en": "All", "ar": "الكل"},
    "buy": {"en": "Buy", "ar": "اطلب"},
    "order": {"en": "Order", "ar": "اطلب"},
    "order_now": {"en": "Order Now", "ar": "اطلب الآن"},
    "place_order": {"en": "Place Order", "ar": "اطلب الآن"},
    "confirm": {"en": "Confirm", "ar": "تأكيد"},
    "full_name": {"en": "Full Name", "ar": "الاسم الكامل"},
    "phone": {"en": "Phone", "ar": "رقم الهاتف"},
    "location": {"en": "Location", "ar": "الموقع"},
    "quantity": {"en": "Quantity", "ar": "الكمية"},
    "notes": {"en": "Notes", "ar": "ملاحظات"},
    "delivery": {"en": "Delivery", "ar": "توصيل"},
    "total": {"en": "Total", "ar": "المجموع"},
    "about_title": {"en": "About Us", "ar": "من نحن"},
    "about_p1": {
        "en": "A modern home & kitchen decor store — mugs, candles, vases, bamboo, and more.",
        "ar": "متجر عصري لديكور المنزل والمطبخ — أكواب، شموع، مزهريات، خيزران، والمزيد.",
    },
    "about_p2": {
        "en": "$5 delivery · Premium quality · Modern designs",
        "ar": "توصيل 5$ · جودة عالية · تصاميم حديثة",
    },
    "contact_title": {"en": "Contact", "ar": "تواصل"},
    "contact_phone": {"en": "Phone", "ar": "هاتف"},
    "contact_location": {"en": "Location", "ar": "موقع"},
    "contact_country": {"en": "Lebanon", "ar": "لبنان"},
    "order_placed": {"en": "Order Placed!", "ar": "تم الطلب!"},
    "order_thanks": {
        "en": "Thanks {name} — we'll call {phone}",
        "ar": "شكراً {name} — سنتصل على {phone}",
    },
    "missing_fields": {
        "en": "Please fill in name, phone, and location.",
        "ar": "يرجى إدخال الاسم الكامل، رقم الهاتف، والموقع.",
    },
    "lang_en": {"en": "EN", "ar": "EN"},
    "lang_ar": {"en": "Arabic", "ar": "عربي"},
}


def get_text(lang, key, **kwargs):
    entry = TEXT.get(key, {})
    text = entry.get(lang) or entry.get("en") or key
    if kwargs:
        text = text.format(**kwargs)
    return text
