DELIVERY_FEE = 5.0

HERO_IMAGE = "https://images.unsplash.com/photo-1616046229476-836627431c86?w=900&q=80&auto=format&fit=crop"
PROMO_BEST_IMAGE = "https://images.unsplash.com/photo-1602607890207-05787a629644?w=400&q=80&auto=format&fit=crop"
PROMO_NEW_IMAGE = "https://images.unsplash.com/photo-1578749552332-15f473d964c9?w=400&q=80&auto=format&fit=crop"

MENU_GROUPS = {
    "decorations": {
        "name_en": "Decorations",
        "name_ar": "ديكور",
        "icon": "✨",
        "img": "https://images.unsplash.com/photo-1616486338812-3adae4b114f9?w=200&h=200&q=80&auto=format&fit=crop",
        "cats": ["candles", "vase", "bead", "tissue"],
    },
    "kitchen_wear": {
        "name_en": "Kitchen Wear",
        "name_ar": "أدوات المطبخ",
        "icon": "🍳",
        "img": "https://images.unsplash.com/photo-1556911220-e15b29be8c8f?w=200&h=200&q=80&auto=format&fit=crop",
        "cats": ["glassware", "plates", "utensils", "bowls", "mugs"],
    },
    "plastic_storage": {
        "name_en": "Plastic & Storage",
        "name_ar": "بلاستيك وتخزين",
        "icon": "📦",
        "img": "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=200&h=200&q=80&auto=format&fit=crop",
        "cats": ["plastic_storage"],
    },
    "handmade_mugs": {
        "name_en": "Handmade Mugs",
        "name_ar": "أكواب يدوية",
        "icon": "☕",
        "img": "https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=200&h=200&q=80&auto=format&fit=crop",
        "cats": ["handmade_mugs"],
    },
    "trays": {
        "name_en": "Trays",
        "name_ar": "صواني",
        "icon": "🪴",
        "img": "https://images.unsplash.com/photo-1556909212-d5b604d0e684?w=200&h=200&q=80&auto=format&fit=crop",
        "cats": ["trays"],
    },
}

CATEGORIES = {
    "candles": {"name_en": "Candles", "name_ar": "شموع", "icon": "🕯️"},
    "vase": {"name_en": "Vase", "name_ar": "مزهريات", "icon": "🏺"},
    "bead": {"name_en": "Bead", "name_ar": "خرز ديكور", "icon": "📿"},
    "tissue": {"name_en": "Tissue Boxes", "name_ar": "علب مناديل", "icon": "🧻"},
    "glassware": {"name_en": "Glass Wear", "name_ar": "أواني زجاجية", "icon": "🥃"},
    "plates": {"name_en": "Plates", "name_ar": "أطباق", "icon": "🍽️"},
    "utensils": {"name_en": "Utensils", "name_ar": "أدوات", "icon": "🥄"},
    "bowls": {"name_en": "Bowls", "name_ar": "أوعية", "icon": "🥣"},
    "mugs": {"name_en": "Mugs", "name_ar": "أكواب", "icon": "☕"},
    "plastic_storage": {"name_en": "Plastic & Storage", "name_ar": "بلاستيك وتخزين", "icon": "📦"},
    "handmade_mugs": {"name_en": "Handmade Mugs", "name_ar": "أكواب يدوية", "icon": "☕"},
    "trays": {"name_en": "Trays", "name_ar": "صواني", "icon": "🪴"},
}

PRODUCTS = [
    # Decorations — Candles
    {"id": 1, "category": "candles", "name_en": "Olive Scented Candle", "name_ar": "شمعة معطرة زيتية", "price": 18.0, "emoji": "🕯️"},
    {"id": 2, "category": "candles", "name_en": "Decor Candle Holder", "name_ar": "شمعدان ديكور", "price": 28.0, "emoji": "🕯️"},
    {"id": 3, "category": "candles", "name_en": "Candle Set", "name_ar": "طقم شموع", "price": 42.0, "emoji": "🕯️"},
    # Decorations — Vase
    {"id": 4, "category": "vase", "name_en": "Glass Vase", "name_ar": "مزهرية زجاجية", "price": 38.0, "emoji": "🏺"},
    {"id": 5, "category": "vase", "name_en": "Ceramic Vase", "name_ar": "مزهرية سيراميك", "price": 42.0, "emoji": "🏺"},
    # Decorations — Bead
    {"id": 6, "category": "bead", "name_en": "Decor Bead Garland", "name_ar": "سلسلة خرز ديكور", "price": 24.0, "emoji": "📿"},
    {"id": 7, "category": "bead", "name_en": "Beaded Mirror Frame", "name_ar": "إطار خرز للمرآة", "price": 48.0, "emoji": "📿"},
    # Decorations — Tissue boxes
    {"id": 8, "category": "tissue", "name_en": "Wooden Tissue Box", "name_ar": "علبة مناديل خشبية", "price": 18.0, "emoji": "🧻"},
    {"id": 9, "category": "tissue", "name_en": "Metal Tissue Box", "name_ar": "علبة مناديل معدنية", "price": 22.0, "emoji": "🧻"},
    # Kitchen Wear — Glass wear
    {"id": 10, "category": "glassware", "name_en": "Glass Pitcher", "name_ar": "إبريق زجاجي", "price": 24.0, "emoji": "🥃"},
    {"id": 11, "category": "glassware", "name_en": "Glass Cup Set", "name_ar": "طقم أكواب زجاج", "price": 30.0, "emoji": "🥃"},
    # Kitchen Wear — Plates
    {"id": 12, "category": "plates", "name_en": "Ceramic Serving Plate", "name_ar": "طبق تقديم سيراميك", "price": 25.0, "emoji": "🍽️"},
    {"id": 13, "category": "plates", "name_en": "Dinner Plate Set", "name_ar": "طقم أطباق عشاء", "price": 80.0, "emoji": "🍽️"},
    # Kitchen Wear — Utensils
    {"id": 14, "category": "utensils", "name_en": "Wooden Utensil Set", "name_ar": "طقم أدوات خشبية", "price": 26.0, "emoji": "🥄"},
    {"id": 15, "category": "utensils", "name_en": "Decor Spoon & Fork Set", "name_ar": "ملاعق وسكاكين ديكور", "price": 32.0, "emoji": "🥄"},
    # Kitchen Wear — Bowls
    {"id": 16, "category": "bowls", "name_en": "Ceramic Mixing Bowl", "name_ar": "وعاء خلط سيراميك", "price": 22.0, "emoji": "🥣"},
    {"id": 17, "category": "bowls", "name_en": "Serving Bowl Set", "name_ar": "طقم أوعية تقديم", "price": 45.0, "emoji": "🥣"},
    # Kitchen Wear — Mugs
    {"id": 18, "category": "mugs", "name_en": "Classic Kitchen Mug", "name_ar": "كوب مطبخ كلاسيكي", "price": 10.0, "emoji": "☕"},
    {"id": 19, "category": "mugs", "name_en": "Stackable Mug Set", "name_ar": "طقم أكواب قابل للتكديس", "price": 28.0, "emoji": "☕"},
    # Plastic & Storage
    {"id": 20, "category": "plastic_storage", "name_en": "Storage Container Set", "name_ar": "طقم حاويات تخزين", "price": 20.0, "emoji": "📦"},
    {"id": 21, "category": "plastic_storage", "name_en": "Spice Storage Jars", "name_ar": "علب بهارات", "price": 18.0, "emoji": "📦"},
    {"id": 22, "category": "plastic_storage", "name_en": "Fridge Storage Boxes", "name_ar": "علب تخزين للثلاجة", "price": 24.0, "emoji": "📦"},
    # Handmade mugs
    {"id": 23, "category": "handmade_mugs", "name_en": "Handmade Ceramic Mug", "name_ar": "كوب سيراميك يدوي", "price": 12.0, "emoji": "☕"},
    {"id": 24, "category": "handmade_mugs", "name_en": "Olive Classic Mug", "name_ar": "كوب زيتي كلاسيكي", "price": 15.0, "emoji": "☕"},
    {"id": 25, "category": "handmade_mugs", "name_en": "Family Handmade Mug Set", "name_ar": "مجموعة أكواب عائلية", "price": 35.0, "emoji": "☕"},
    # Trays
    {"id": 26, "category": "trays", "name_en": "Wooden Serving Tray", "name_ar": "صينية تقديم خشبية", "price": 32.0, "emoji": "🪴"},
    {"id": 27, "category": "trays", "name_en": "Bamboo Tray", "name_ar": "صينية خيزران", "price": 22.0, "emoji": "🪴"},
    {"id": 28, "category": "trays", "name_en": "Decorative Ottoman Tray", "name_ar": "صينية ديكور", "price": 38.0, "emoji": "🪴"},
]
