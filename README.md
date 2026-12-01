# Zomato Delhi NCR — Order Food Online (Django Project)

A beginner-friendly Django web application inspired by **Zomato Delhi NCR (Order Food Online)**, built using Django's **MVT (Model-View-Template)** architecture, SQLite database, Django Template Language (DTL), HTML, CSS, and basic JavaScript.

**Live Demo:** https://zomato-django-project.vercel.app

---

## Features

- **Delhi NCR Food Delivery Home Page (`/`, `/ncr/order-food-online/`):**
  - Zomato-style navbar with location dropdown and live search bar (`GET` query).
  - Category tabs (`Delivery`, `Dining Out`, `Nightlife`) and filter pills (`Pure Veg`, `Rating: 4.0+`, `Fast Delivery`, `Under ₹300 for two`, price/rating sorting).
  - **Inspiration for your first order** circular dish carousel.
  - **Top brands for you** restaurant carousel.
  - Dynamic 3-column restaurant cards loaded from SQLite.
- **Restaurant Menu & Reviews (`/restaurant/<restaurant_id>/`):**
  - Displays restaurant details, Veg/Non-Veg menu items, prices, and offers.
  - Allows customers to submit ratings and reviews via a `POST` form with CSRF protection and validation.
- **Online Food Ordering (`/orders/place/<restaurant_id>/<item_id>/` & `/orders/`):**
  - `POST` checkout form with 10-digit mobile number validation, quantity validation, and live JavaScript bill calculation (`Item Total + ₹30 delivery fee`).
  - Order confirmation summary page and order history page with search, status filtering, and order cancellation.
- **Partner Restaurant Registration (`/add-restaurant/`):**
  - `POST` form allowing new Delhi NCR restaurants to be added directly to the database.
- **Django Admin Panel (`/admin/`):**
  - Customized admin views (`list_display`, `search_fields`, `list_filter`) for `Restaurant`, `MenuItem`, `Review`, and `FoodOrder`.

---

## Django Concepts Used

- **Project & Apps:** Multi-app structure (`zomato_site` project with `restaurants` and `orders` apps).
- **Routing:** `path()`, `re_path()` with regex (`delivery/<city_slug>`), multiple URL parameters (`cuisine/<cuisine_name>/<veg_only>/`, `place/<restaurant_id>/<item_id>/`), and `**kwargs`.
- **Views:** Function-Based Views (`home`, `restaurant_detail`, `place_order`, `order_list`, `add_restaurant`, etc.) and a Class-Based View (`AboutView`).
- **Templates & DTL:** Project-level `base.html`, `{% extends %}`, `{% block %}`, `{% include %}` (navbar & footer), `{% url %}`, `{% csrf_token %}`, `{% empty %}`, and filters (`upper`, `lower`, `title`, `capfirst`, `truncatewords`, `linebreaks`, `add`, `divisibleby`, `first`, `last`, `length`, `slice`, `join`).
- **ORM & SQLite:** `models.Model` (`CharField`, `IntegerField`, `DateField`), `create()`, `all()`, `get()`, `filter()`, `exclude()`, `order_by()`, query chaining, `values()`, `first()`, `last()`, and `count()`.
- **Forms & Security:** `GET` and `POST` HTML forms, `CsrfViewMiddleware` with `{% csrf_token %}`, and server-side input validation.

---

## Folder Structure

```text
zomato/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── pyproject.toml
├── zomato_site/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── restaurants/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── templates/restaurants/
│       ├── home.html
│       ├── filtered_list.html
│       ├── restaurant_detail.html
│       ├── add_restaurant.html
│       └── about.html
├── orders/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── templates/orders/
│       ├── place_order.html
│       ├── order_success.html
│       └── order_list.html
├── templates/
│   ├── base.html
│   └── includes/
│       ├── navbar.html
│       └── footer.html
└── static/
    ├── css/style.css
    ├── js/main.js
    └── images/
```

---

## Running Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/saarthxkk/Django-Project.git
   cd Django-Project
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations (if needed) and start the server:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. **Open in your browser:**
   - App: `http://127.0.0.1:8000/`
   - Orders: `http://127.0.0.1:8000/orders/`
   - Admin: `http://127.0.0.1:8000/admin/` (Default demo credentials: `admin` / `admin123`)

> **Note on Vercel Deployment:** The hosted Vercel preview reads from the pre-seeded SQLite database. Because Vercel serverless functions run on a read-only filesystem, submitting new `POST` orders, reviews, or restaurants persists only when running locally with `python manage.py runserver`.
