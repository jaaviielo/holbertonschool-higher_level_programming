#!/usr/bin/env python3

from flask import Flask, render_template, request
import json
import csv
import sqlite3

app = Flask(__name__)


def create_database():
    conn = sqlite3.connect('products.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    ''')

    cursor.executemany('''
        INSERT OR IGNORE INTO Products
        (id, name, category, price)
        VALUES (?, ?, ?, ?)
    ''', [
        (1, 'Laptop', 'Electronics', 799.99),
        (2, 'Coffee Mug', 'Home Goods', 15.99)
    ])

    conn.commit()
    conn.close()


def read_json():
    with open('products.json', 'r') as file:
        products = json.load(file)

    return products


def read_csv():
    with open('products.csv', 'r', newline='') as file:
        products = csv.DictReader(file)

        return list(products)


def read_sql():
    conn = sqlite3.connect('products.db')
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Products')

    products = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return products


@app.route('/products')
def products():
    source = request.args.get('source')
    product_id = request.args.get('id')

    try:
        if source == 'json':
            products_list = read_json()

        elif source == 'csv':
            products_list = read_csv()

        elif source == 'sql':
            products_list = read_sql()

        else:
            return render_template(
                'product_display.html',
                error="Wrong source",
                products=[]
            )

        if product_id:
            products_list = [
                product for product in products_list
                if str(product['id']) == product_id
            ]

            if not products_list:
                return render_template(
                    'product_display.html',
                    error="Product not found",
                    products=[]
                )

        return render_template(
            'product_display.html',
            products=products_list,
            error=None
        )

    except (sqlite3.Error, OSError, json.JSONDecodeError) as error:
        return render_template(
            'product_display.html',
            error=f"Database or file error: {error}",
            products=[]
        )


if __name__ == '__main__':
    create_database()
    app.run(debug=True, port=5000)
