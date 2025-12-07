from flask import Flask, render_template, request, redirect, url_for
from database import init_db, add_product, get_products, search_products, add_order, get_orders

app = Flask(__name__)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/kasir", methods=["GET", "POST"])
def kasir():
    products = get_products()

    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]
        stock = request.form["stock"]
        add_product(name, price, stock)
        return redirect(url_for("kasir"))

    query = request.args.get("search")
    if query:
        products = search_products(query)

    return render_template("kasir.html", products=products)

@app.route("/pesanan")
def pesanan():
    orders = get_orders()
    return render_template("pesanan.html", orders=orders)

@app.route("/inventory")
def inventory():
    products = get_products()
    return render_template("inventory.html", products=products)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)