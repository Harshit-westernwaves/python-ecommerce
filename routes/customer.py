from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Product, CartItem, Wishlist, Order, OrderItem, Address
import json

customer = Blueprint('customer', __name__)

@customer.route('/')
def home():
    products = Product.query.all()
    # Parse images for display (take first one)
    for p in products:
        imgs = p.get_images()
        p.main_image = imgs[0] if imgs else 'https://via.placeholder.com/300'
    return render_template('customer/home.html', products=products)

@customer.route('/product/<int:id>')
def product_detail(id):
    product = Product.query.get_or_404(id)
    images = product.get_images()
    return render_template('customer/product_detail.html', product=product, images=images)

@customer.route('/cart')
@login_required
def cart():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = 0
    for item in cart_items:
        discounted_price = item.product.price * (1 - item.product.discount / 100)
        total += discounted_price * item.quantity
    return render_template('customer/cart.html', cart_items=cart_items, total=round(total, 2))

@customer.route('/add_to_cart/<int:product_id>', methods=['POST'])
@login_required
def add_to_cart(product_id):
    quantity = int(request.form.get('quantity', 1))
    product = Product.query.get_or_404(product_id)
    
    if product.stock < quantity:
        flash('Not enough stock available.', 'error')
        return redirect(url_for('customer.product_detail', id=product_id))

    cart_item = CartItem.query.filter_by(user_id=current_user.id, product_id=product_id).first()
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(user_id=current_user.id, product_id=product_id, quantity=quantity)
        db.session.add(cart_item)
    
    db.session.commit()
    flash('Added to cart!', 'success')
    return redirect(url_for('customer.cart'))

@customer.route('/cart/update/<int:id>', methods=['POST'])
@login_required
def update_cart(id):
    cart_item = CartItem.query.get_or_404(id)
    if cart_item.user_id != current_user.id:
        return "Access Denied", 403
    
    new_quantity = int(request.form.get('quantity'))
    if new_quantity > 0:
        if cart_item.product.stock < new_quantity:
            flash(f'Only {cart_item.product.stock} units available.', 'error')
        else:
            cart_item.quantity = new_quantity
            db.session.commit()
    else:
        db.session.delete(cart_item)
        db.session.commit()
    return redirect(url_for('customer.cart'))

@customer.route('/cart/remove/<int:id>')
@login_required
def remove_from_cart(id):
    cart_item = CartItem.query.get_or_404(id)
    if cart_item.user_id == current_user.id:
        db.session.delete(cart_item)
        db.session.commit()
    return redirect(url_for('customer.cart'))

@customer.route('/wishlist')
@login_required
def wishlist():
    items = Wishlist.query.filter_by(user_id=current_user.id).all()
    return render_template('customer/wishlist.html', items=items)

@customer.route('/wishlist/add/<int:product_id>')
@login_required
def add_to_wishlist(product_id):
    exists = Wishlist.query.filter_by(user_id=current_user.id, product_id=product_id).first()
    if not exists:
        item = Wishlist(user_id=current_user.id, product_id=product_id)
        db.session.add(item)
        db.session.commit()
        flash('Added to wishlist!', 'success')
    else:
        flash('Already in wishlist.', 'info')
    return redirect(url_for('customer.wishlist'))

@customer.route('/wishlist/remove/<int:id>')
@login_required
def remove_from_wishlist(id):
    item = Wishlist.query.get_or_404(id)
    if item.user_id == current_user.id:
        db.session.delete(item)
        db.session.commit()
    return redirect(url_for('customer.wishlist'))

@customer.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    if not cart_items:
        flash('Your cart is empty.', 'error')
        return redirect(url_for('customer.home'))
        
    total = 0
    for item in cart_items:
        discounted_price = item.product.price * (1 - item.product.discount / 100)
        total += discounted_price * item.quantity
    
    if request.method == 'POST':
        # Process Address
        address_line = request.form.get('address')
        city = request.form.get('city')
        zip_code = request.form.get('zip')
        
        # Save address if new (simplified logic)
        address = Address(user_id=current_user.id, address_line=address_line, city=city, zip_code=zip_code)
        db.session.add(address)
        
        # Create Order
        order = Order(user_id=current_user.id, total_price=total, status='Completed')
        db.session.add(order)
        db.session.commit() # Commit to get order ID
        
        # Move cart items to order items
        for item in cart_items:
            discounted_price = item.product.price * (1 - item.product.discount / 100)
            order_item = OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                price_at_purchase=discounted_price
            )
            db.session.add(order_item)
            # Reduce stock
            item.product.stock -= item.quantity
            db.session.delete(item) # Clear cart
            
        db.session.commit()
        flash('Order placed successfully!', 'success')
        return redirect(url_for('customer.home'))
        
    return render_template('customer/checkout.html', cart_items=cart_items, total=round(total, 2))
