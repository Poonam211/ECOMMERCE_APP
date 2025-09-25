from flask import Blueprint, render_template, request, redirect, url_for, session
import pandas as pd

auth_bp = Blueprint('auth', __name__, template_folder='../../templates/auth')

# Read users from Excel
def read_users():
    df = pd.read_excel('data_new.xlsx', sheet_name='Users')
    return df.to_dict(orient='records')

def write_users(users):
    df = pd.DataFrame(users)
    with pd.ExcelWriter('data_new.xlsx', mode='a', if_sheet_exists='replace') as writer:
        df.to_excel(writer, sheet_name='Users', index=False)

@auth_bp.route('/manage_users')
def manage_users():
    users = read_users()   # function that loads Users sheet from Excel
    customers = [u for u in users if u['Role'] == 'Customer']
    return render_template('manage_users.html', customers=customers)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        users = read_users()
        user = next((u for u in users if u['Username'] == username and u['Password'] == password), None)
        if user:
            session['user'] = user
            role = user['Role']
            if role == 'Admin':
                return redirect(url_for('auth.manage_users'))
            elif role == 'Seller':
                return redirect(url_for('products.product_list'))
            else:
                return redirect(url_for('products.product_list'))
        else:
            return render_template('login.html', error="Invalid username or password")
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        users = read_users()
        new_id = max([u['UserID'] for u in users], default=0) + 1
        new_user = {
            'UserID': new_id,
            'Username': request.form.get('username'),
            'Password': request.form.get('password'),
            'Email': request.form.get('email'),
            'Role': 'Customer'  # Only customers can register
        }
        users.append(new_user)
        write_users(users)
        return redirect(url_for('auth.login'))
    return render_template('register.html')


@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))

@auth_bp.route('/edit_user/<int:user_id>', methods=['GET', 'POST'])
def edit_user(user_id):
    users = read_users()
    user = next((u for u in users if u['UserID'] == user_id), None)
    if not user:
        return "User not found", 404

    if request.method == 'POST':
        user['Username'] = request.form.get('username')
        user['Email'] = request.form.get('email')
        user['Password'] = request.form.get('password')
        # Keep role fixed as Customer
        write_users(users)
        return redirect(url_for('auth.manage_users'))

    return render_template('edit_user.html', user=user)


@auth_bp.route('/delete_user/<int:user_id>')
def delete_user(user_id):
    users = read_users()
    users = [u for u in users if u['UserID'] != user_id]

    # Reassign IDs sequentially from 1
    for idx, u in enumerate(users, start=1):
        u['UserID'] = idx

    write_users(users)
    return redirect(url_for('auth.manage_users'))
