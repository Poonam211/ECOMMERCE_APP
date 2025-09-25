from flask import Blueprint, render_template, request, redirect, url_for
import pandas as pd

customers_bp = Blueprint('customers', __name__, template_folder='../../templates/customers')

def read_customers():
    df = pd.read_excel('data_new.xlsx', sheet_name='Customers')
    return df.to_dict(orient='records')

def write_customers(customers):
    df = pd.DataFrame(customers)
    df.to_excel('data_new.xlsx', sheet_name='Customers', index=False)

@customers_bp.route('/')
def customer_list():
    customers = read_customers()
    return render_template('details.html', customers=customers)

@customers_bp.route('/add', methods=['GET','POST'])
def add_customer():
    if request.method=='POST':
        customers = read_customers()
        new_id = max([c['CustomerID'] for c in customers], default=0)+1
        new_customer = {
            'CustomerID': new_id,
            'Name': request.form['name'],
            'Email': request.form['email'],
            'Phone': request.form['phone']
        }
        customers.append(new_customer)
        write_customers(customers)
        return redirect(url_for('customers.customer_list'))
    return render_template('add_customer.html')

@customers_bp.route('/edit/<int:customer_id>', methods=['GET','POST'])
def edit_customer(customer_id):
    customers = read_customers()
    customer = next((c for c in customers if c['CustomerID']==customer_id), None)
    if request.method=='POST':
        customer['Name'] = request.form['name']
        customer['Email'] = request.form['email']
        customer['Phone'] = request.form['phone']
        write_customers(customers)
        return redirect(url_for('customers.customer_list'))
    return render_template('edit_customer.html', customer=customer)

@customers_bp.route('/delete/<int:customer_id>')
def delete_customer(customer_id):
    customers = read_customers()
    customers = [c for c in customers if c['CustomerID'] != customer_id]
    write_customers(customers)
    return redirect(url_for('customers.customer_list'))
