import os
from database import (
    add_product,
    delete_product,
    get_all_orders,
    get_all_products,
    init_db,
)
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
init_db()

@app.route("/", methods=["GET", "POST"])
def home():
  if request.method == "POST":
    product_name = request.form.get("name")
    product_price = request.form.get("price")

    if product_name and product_price:
      add_product(product_name, product_price)

    return redirect(url_for("home"))

  products = get_all_products()
  try:
    orders = get_all_orders() # گرفتن سفارش‌ها از دیتابیس
  except Exception:
    orders = []
    return render_template("index.html", products=products, orders=orders)

  
@app.route("/delete/<int:product_id>")
def delete(product_id):
  delete_product(product_id)
  return redirect(url_for("home"))

if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port)

   
