from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Product, Order
import json

admin = Blueprint('admin', __name__, url_prefix='/admin')

@admin.before_request
@login_required
def require_admin():
    if current_user.role != 'admin':
        flash("Access Denied", "error")
        return redirect(url_for('customer.home'))

@admin.route('/dashboard')
def dashboard():
    products = Product.query.all()
    return render_template('admin/dashboard.html', products=products)

@admin.route('/product/new', methods=['GET', 'POST'])
def new_product():
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        price = float(request.form.get('price'))
        discount = float(request.form.get('discount', 0))
        stock = int(request.form.get('stock'))
        # Handle images: Expecting comma-separated URLs for simplicity or JSON string
        images_str = request.form.get('images') 
        try:
             # Try parsing as JSON first, else split by comma
            images = json.loads(images_str)
        except:
            images = [img.strip() for img in images_str.split(',') if img.strip()]
        
        product = Product(
            name=name,
            description=description,
            price=price,
            discount=discount,
            stock=stock,
            images=json.dumps(images)
        )
        db.session.add(product)
        db.session.commit()
        flash('Product created successfully!', 'success')
        return redirect(url_for('admin.dashboard'))
    return render_template('admin/product_form.html', action='New')

@admin.route('/product/edit/<int:id>', methods=['GET', 'POST'])
def edit_product(id):
    product = Product.query.get_or_404(id)
    if request.method == 'POST':
        product.name = request.form.get('name')
        product.description = request.form.get('description')
        product.price = float(request.form.get('price'))
        product.discount = float(request.form.get('discount', 0))
        product.stock = int(request.form.get('stock'))
        
        images_str = request.form.get('images')
        try:
            images = json.loads(images_str)
        except:
            images = [img.strip() for img in images_str.split(',') if img.strip()]
        product.images = json.dumps(images)
        
        db.session.commit()
        flash('Product updated successfully!', 'success')
        return redirect(url_for('admin.dashboard'))
    
    # Pre-fill images as JSON string for editing
    return render_template('admin/product_form.html', product=product, action='Edit')

@admin.route('/product/delete/<int:id>', methods=['POST'])
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    flash('Product deleted successfully!', 'success')
    return redirect(url_for('admin.dashboard'))

@admin.route('/inventory')
def inventory():
    products = Product.query.all()
    return render_template('admin/inventory.html', products=products)

@admin.route('/inventory/update/<int:id>', methods=['POST'])
def update_inventory(id):
    product = Product.query.get_or_404(id)
    new_stock = int(request.form.get('stock'))
    product.stock = new_stock
    db.session.commit()
    flash(f'Stock updated for {product.name}', 'success')
    return redirect(url_for('admin.inventory'))

@admin.route('/sales')
def sales():
    orders = Order.query.all() # In a real app, filter by status 'Completed' etc.
    return render_template('admin/sales.html', orders=orders)
