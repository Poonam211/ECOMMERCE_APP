from flask import Blueprint, render_template, request, redirect, url_for
import pandas as pd

products_bp = Blueprint('products', __name__, template_folder='../../templates/products')

def read_products():
    df = pd.read_excel('data_new.xlsx', sheet_name='Products')
    return df.to_dict(orient='records')

def write_products(products):
    df = pd.DataFrame(products)
    with pd.ExcelWriter('data_new.xlsx', mode='a', if_sheet_exists='replace') as writer:
        df.to_excel(writer, sheet_name='Products', index=False)

@products_bp.route('/')
def product_list():
    products = read_products()
    return render_template('product_list.html', products=products)

@products_bp.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        products = read_products()
        new_id = max([p["ProductID"] for p in products], default=0) + 1
        new_product = {
            "ProductID": new_id,
            "Name": request.form["name"],
            "Price": float(request.form["price"]),
            "Stock": int(request.form["stock"])
        }
        products.append(new_product)
        write_products(products)
        return redirect(url_for('products.product_list'))
    return render_template('add_product.html')

@products_bp.route('/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    products = read_products()
    product = next((p for p in products if p['ProductID'] == product_id), None)
    if request.method == 'POST':
        product['Name'] = request.form['name']
        product['Price'] = float(request.form['price'])
        product['Stock'] = int(request.form['stock'])
        write_products(products)
        return redirect(url_for('products.product_list'))
    return render_template('edit_product.html', product=product)


@products_bp.route('/delete/<int:product_id>')
def delete_product(product_id):
    products = read_products()
    products = [p for p in products if p['ProductID'] != product_id]

    # Reassign ProductID sequentially from 1
    for idx, p in enumerate(products, start=1):
        p['ProductID'] = idx

    write_products(products)
    return redirect(url_for('products.product_list'))

