from flask import Flask, render_template, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "ecommerce123"

products = [
    {"id": 1, "name": "Wireless Headphones", "price": 999, "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=300", "description": "High quality wireless headphones with noise cancellation and 20hr battery life."},
    {"id": 2, "name": "Smart Watch", "price": 1499, "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=300", "description": "Feature packed smart watch with health tracking and notification support."},
    {"id": 3, "name": "Laptop Bag", "price": 499, "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=300", "description": "Stylish and durable laptop bag fits upto 15 inch laptops."},
    {"id": 4, "name": "Bluetooth Speaker", "price": 799, "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=300", "description": "Portable bluetooth speaker with 360 degree sound and 10hr battery."},
    {"id": 5, "name": "Phone Stand", "price": 299, "image": "https://images.unsplash.com/photo-1586953208448-b95a79798f07?w=300", "description": "Adjustable phone stand for desk use, compatible with all phones."},
    {"id": 6, "name": "USB Hub", "price": 599, "image": "https://images.unsplash.com/photo-1625842268584-8f3296236761?w=300", "description": "7 port USB hub with fast charging support and compact design."},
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