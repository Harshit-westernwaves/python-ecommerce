import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import create_app
from models import db, User, Product
from werkzeug.security import generate_password_hash

class BasicTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app({
            'TESTING': True,
            'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
            'WTF_CSRF_ENABLED': False
        })
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'ShopMUI', response.data)

    def test_user_signup(self):
        response = self.client.post('/sign-up', data=dict(
            email='test@example.com',
            phone='1234567890',
            password='Password1',
            confirm_password='Password1'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Account created successfully', response.data)
        
        with self.app.app_context():
            user = User.query.filter_by(email='test@example.com').first()
            self.assertIsNotNone(user)

    def test_admin_product_creation(self):
        # Create admin
        with self.app.app_context():
            admin = User(email='admin@example.com', phone_number='0000000000', password_hash=generate_password_hash('AdminPass1'), role='admin')
            db.session.add(admin)
            db.session.commit()

        # Login as admin
        self.client.post('/login', data=dict(
            email='admin@example.com',
            password='AdminPass1'
        ), follow_redirects=True)

        # Create product
        response = self.client.post('/admin/product/new', data=dict(
            name='Test Product',
            description='Test Description',
            price=10.0,
            stock=100,
            images='http://example.com/image.png'
        ), follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Product created successfully', response.data)
        
        with self.app.app_context():
            product = Product.query.filter_by(name='Test Product').first()
            self.assertIsNotNone(product)

if __name__ == '__main__':
    unittest.main()
