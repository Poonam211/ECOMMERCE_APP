from flask import Flask, session
from routes.auth.auth import auth_bp
from routes.products.products import products_bp
from routes.customers.customers import customers_bp
from routes.orders.orders import orders_bp
from flask import Flask, session, render_template


app = Flask(__name__)
app.secret_key = "your_secret_key"

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(products_bp, url_prefix='/products')
app.register_blueprint(customers_bp, url_prefix='/customers')
app.register_blueprint(orders_bp, url_prefix='/orders')

# Pass logged-in user info to all templates
@app.context_processor
def inject_user():
    return dict(logged_in_user=session.get('user'))

# Home route
@app.route('/')
def home():
    return render_template('home.html')


if __name__ == '__main__':
    app.run(debug=True)
