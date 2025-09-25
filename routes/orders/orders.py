from flask import Blueprint, render_template, request, redirect, url_for, session
import pandas as pd

orders_bp = Blueprint('orders', __name__, template_folder='../../templates/orders')

def read_orders():
    df = pd.read_excel('data_new.xlsx', sheet_name='Orders')
    return df.to_dict(orient='records')

def write_orders(orders):
    df = pd.DataFrame(orders)
    with pd.ExcelWriter('data_new.xlsx', mode='a', if_sheet_exists='replace') as writer:
        df.to_excel(writer, sheet_name='Orders', index=False)

def read_products():
    df = pd.read_excel('data_new.xlsx', sheet_name='Products')
    return df.to_dict(orient='records')

def write_products(products):
    df = pd.DataFrame(products)
    with pd.ExcelWriter('data_new.xlsx', mode='a', if_sheet_exists='replace') as writer:
        df.to_excel(writer, sheet_name='Products', index=False)

@orders_bp.route('/')
def order_history():
    orders = read_orders()
    return render_template('order_history.html', orders=orders)

@orders_bp.route('/buy/<int:product_id>', methods=['GET','POST'])
def buy_product(product_id):
    products = read_products()
    product = next((p for p in products if p['ProductID']==product_id), None)
    if request.method=='POST':
        quantity = int(request.form['quantity'])
        if quantity>product['Stock']:
            return "Quantity exceeds available stock!"
        product['Stock'] -= quantity
        write_products(products)

        orders = read_orders()
        new_id = max([o['OrderID'] for o in orders], default=0)+1
        new_order = {
            'OrderID': new_id,
            'UserID': session['user']['UserID'],   # ✅ Add this
            'ProductName': product['Name'],
            'Quantity': quantity,
            'Price': product['Price'],
            'Total': product['Price'] * quantity
        }

        orders.append(new_order)
        write_orders(orders)
        #return "Your order has been placed successfully!"
        return render_template('order_success.html')

    return render_template('buy_product.html', product=product)


@orders_bp.route('/edit/<int:order_id>', methods=['GET', 'POST'])
def edit_order(order_id):
    orders = read_orders()
    order = next((o for o in orders if o['OrderID'] == order_id), None)
    if not order:
        return "Order not found", 404

    if request.method == 'POST':
        order['Quantity'] = int(request.form['quantity'])
        order['Total'] = order['Price'] * order['Quantity']
        write_orders(orders)
        return redirect(url_for('orders.order_history'))

    return render_template('edit_order.html', order=order)


@orders_bp.route('/delete/<int:order_id>')
def delete_order(order_id):
    orders = read_orders()
    orders = [o for o in orders if o['OrderID'] != order_id]

    # Reassign OrderID sequentially from 1
    for idx, o in enumerate(orders, start=1):
        o['OrderID'] = idx

    write_orders(orders)
    return redirect(url_for('orders.order_history'))

