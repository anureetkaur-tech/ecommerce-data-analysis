from flask import Flask, render_template, request, redirect
from db import get_connection

app = Flask(__name__)

@app.route('/')
def index():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM PRODUCTS")
    products = cursor.fetchall()

    return render_template('index.html', products=products)

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    product_id = request.form['product_id']
    quantity = request.form['quantity']
    user_id = 1

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO CART (USER_ID, PRODUCT_ID, QUANTITY) VALUES (%s, %s, %s)",
        (user_id, product_id, quantity)
    )
    conn.commit()

    return redirect('/')

@app.route('/cart')
def cart():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT p.PRODUCT_NAME, p.PRICE, c.QUANTITY
        FROM CART c
        JOIN PRODUCTS p ON c.PRODUCT_ID = p.PRODUCT_ID
    """)
    items = cursor.fetchall()

    return render_template('cart.html', items=items)

if __name__ == '__main__':
    app.run(debug=True)