import os
import re
import secrets
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_RE = re.compile(r"^[6-9]\d{9}$")

DELIVERY_FEE = 40
GST_RATE = 0.05
MAX_ITEM_QTY = 20

LOCATIONS = [
    "Noida - Sector 18",
    "Noida - Sector 62",
    "Indirapuram",
    "Delhi - Connaught Place",
    "Gurugram - Sector 29",
]

CATEGORIES = [
    {"slug": "pizza", "name": "Pizza", "color": "#FEE2E2", "glyph": "PZ"},
    {"slug": "biryani", "name": "Biryani", "color": "#FEF3C7", "glyph": "BR"},
    {"slug": "burgers", "name": "Burgers", "color": "#FFEDD5", "glyph": "BG"},
    {"slug": "chinese", "name": "Chinese", "color": "#FCE7F3", "glyph": "CH"},
    {"slug": "rolls", "name": "Rolls", "color": "#DCFCE7", "glyph": "RL"},
    {"slug": "south-indian", "name": "South Indian", "color": "#E0E7FF", "glyph": "SI"},
    {"slug": "desserts", "name": "Desserts", "color": "#F3E8FF", "glyph": "DS"},
    {"slug": "beverages", "name": "Beverages", "color": "#CFFAFE", "glyph": "BV"},
]

OFFERS = {
    "BITE50": {
        "code": "BITE50",
        "title": "50% OFF on Order",
        "subtitle": "Min order ₹249 • Max discount ₹150",
        "badge": "HOT DEAL",
        "type": "percent",
        "value": 50,
        "max_discount": 150,
        "min_order": 249,
        "bg": "linear-gradient(135deg, #E23744 0%, #EA580C 100%)",
    },
    "SAVE100": {
        "code": "SAVE100",
        "title": "Flat ₹100 OFF",
        "subtitle": "Min order ₹499 par seedha bachat",
        "badge": "FAMILY PACK",
        "type": "flat",
        "value": 100,
        "max_discount": 100,
        "min_order": 499,
        "bg": "linear-gradient(135deg, #B91C1C 0%, #7C2D12 100%)",
    },
    "FREEDEL": {
        "code": "FREEDEL",
        "title": "Free Delivery",
        "subtitle": "Min order ₹199 • ₹40 delivery fee maaf",
        "badge": "EXPRESS",
        "type": "free_delivery",
        "value": 40,
        "max_discount": 40,
        "min_order": 199,
        "bg": "linear-gradient(135deg, #D97706 0%, #C2410C 100%)",
    },
}

# Fixed catalog: price INR mein hardcoded hai.
# Real photos ke liye matching filenames static/images/ folder mein rakhein.
DISHES = []
    {
        "id": 1,
        "name": "Margherita Pizza",
        "category": "pizza",
        "price": 249,
        "rating": 4.5,
        "prep_time": "25 min",
        "veg": True,
        "description": "Classic mozzarella, basil aur tangy tomato sauce.",
        "image": "/static/images/margherita-pizza.webp",
        "accent": "#E23744",
    },
    {
        "id": 2,
        "name": "Farmhouse Feast Pizza",
        "category": "pizza",
        "price": 349,
        "rating": 4.6,
        "prep_time": "30 min",
        "veg": True,
        "description": "Onion, capsicum, sweet corn aur fresh mushrooms.",
        "image": "/static/images/farmhouse-pizza.webp",
        "accent": "#EA580C",
    },
    {
        "id": 3,
        "name": "Hyderabadi Chicken Biryani",
        "category": "biryani",
        "price": 299,
        "rating": 4.7,
        "prep_time": "35 min",
        "veg": False,
        "description": "Dum-cooked basmati rice, spices aur mirchi ka salan.",
        "image": "/static/images/chicken-biryani.webp",
        "accent": "#B45309",
    },
    {
        "id": 4,
        "name": "Subz Dum Biryani",
        "category": "biryani",
        "price": 229,
        "rating": 4.4,
        "prep_time": "30 min",
        "veg": True,
        "description": "Aromatic masala veggies aur saffron basmati with raita.",
        "image": "/static/images/veg-biryani.webp",
        "accent": "#D97706",
    }
    {
        "id": 5,
        "name": "Crispy Veg Burger",
        "category": "burgers",
        "price"399:,
    }
        
    