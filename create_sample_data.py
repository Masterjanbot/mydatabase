import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'grocery_store.settings')
django.setup()

from products.models import Category, Product
from users.models import User

def create_sample_data():
    # Get admin user
    try:
        admin_user = User.objects.get(username='admin')
    except User.DoesNotExist:
        print("Admin user not found. Please run create_superuser.py first.")
        return
    
    # Create categories
    categories = [
        {'name': 'Fruits', 'description': 'Fresh fruits and berries'},
        {'name': 'Vegetables', 'description': 'Fresh vegetables and greens'},
        {'name': 'Dairy', 'description': 'Milk, cheese, and dairy products'},
        {'name': 'Bakery', 'description': 'Bread, pastries, and baked goods'},
        {'name': 'Meat', 'description': 'Fresh meat and poultry'},
    ]
    
    created_categories = {}
    for cat_data in categories:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        created_categories[cat_data['name']] = category
        print(f"Category '{category.name}' {'created' if created else 'already exists'}")
    
    # Create sample products
    products = [
        {'name': 'Organic Apples', 'description': 'Fresh organic apples from local farms', 'price': 3.99, 'category': created_categories['Fruits'], 'stock_quantity': 50},
        {'name': 'Fresh Bananas', 'description': 'Ripe bananas perfect for smoothies', 'price': 1.99, 'category': created_categories['Fruits'], 'stock_quantity': 75},
        {'name': 'Tomatoes', 'description': 'Fresh vine-ripened tomatoes', 'price': 2.49, 'category': created_categories['Vegetables'], 'stock_quantity': 30},
        {'name': 'Lettuce', 'description': 'Crispy romaine lettuce', 'price': 1.99, 'category': created_categories['Vegetables'], 'stock_quantity': 25},
        {'name': 'Whole Milk', 'description': 'Fresh whole milk', 'price': 3.49, 'category': created_categories['Dairy'], 'stock_quantity': 40},
        {'name': 'Greek Yogurt', 'description': 'Creamy Greek yogurt', 'price': 4.99, 'category': created_categories['Dairy'], 'stock_quantity': 20},
        {'name': 'Whole Wheat Bread', 'description': 'Freshly baked whole wheat bread', 'price': 2.99, 'category': created_categories['Bakery'], 'stock_quantity': 15},
        {'name': 'Croissants', 'description': 'Buttery French croissants', 'price': 5.99, 'category': created_categories['Bakery'], 'stock_quantity': 12},
        {'name': 'Chicken Breast', 'description': 'Fresh chicken breast fillets', 'price': 8.99, 'category': created_categories['Meat'], 'stock_quantity': 35},
        {'name': 'Ground Beef', 'description': 'Premium ground beef', 'price': 6.99, 'category': created_categories['Meat'], 'stock_quantity': 28},
    ]
    
    for prod_data in products:
        product, created = Product.objects.get_or_create(
            name=prod_data['name'],
            defaults={
                **prod_data,
                'created_by': admin_user,
                'barcode': f'PROD{Product.objects.count() + 1:04d}'
            }
        )
        print(f"Product '{product.name}' {'created' if created else 'already exists'}")
    
    print("\nSample data created successfully!")
    print(f"Categories: {Category.objects.count()}")
    print(f"Products: {Product.objects.count()}")

if __name__ == '__main__':
    create_sample_data()
