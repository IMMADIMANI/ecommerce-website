from flask import Flask, render_template, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "ecommerce123"

products = [
    {"id": 1, "name": "Wireless Headphones", "price": 999, "image": "headphones.jpg", "description": "High quality wireless headphones with noise cancellation and 20hr battery life."},
    {"id": 2, "name": "Smart Watch", "price": 1499, "image": "watch.jpg", "description": "Feature packed smart watch with health tracking and notification support."},
    {"id": 3, "name": "Laptop Bag", "price": 499, "image": "bag.jpg", "description": "Stylish and durable laptop bag fits upto 15 inch laptops."},
    {"id": 4, "name": "Bluetooth Speaker", "price": 799, "image": "speaker.jpg", "description": "Portable bluetooth speaker with 360 degree sound and 10hr battery."},
    {"id": 5, "name": "Phone Stand", "price": 299, "image": "stand.jpg", "description": "Adjustable phone stand for desk use, compatible with all phones."},
    {"id": 6, "name": "USB Hub", "price": 599, "image": "hub.jpg", "description": "7 port USB hub with fast charging support and compact design."},
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/product/<int:id>")
def product_detail(id):
    product = next((p for p in products if p["id"] == id), None)
    return render_template("product.html", product=product)

@app.route("/cart")
def cart():
    cart_items = session.get("cart", [])
    cart_products = []
    total = 0
    for item_id in cart_items:
        product = next((p for p in products if p["id"] == item_id), None)
        if product:
            cart_products.append(product)
            total += product["price"]
    return render_template("cart.html", cart_products=cart_products, total=total)

@app.route("/add_to_cart/<int:id>")
def add_to_cart(id):
    cart = session.get("cart", [])
    cart.append(id)
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.route("/remove/<int:id>")
def remove_from_cart(id):
    cart = session.get("cart", [])
    if id in cart:
        cart.remove(id)
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.route("/clear_cart")
def clear_cart():
    session["cart"] = []
    return redirect(url_for("cart"))

if __name__ == "__main__":
    app.run(debug=True)