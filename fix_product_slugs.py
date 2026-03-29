#!/usr/bin/env python
import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'grocery_store.settings')
django.setup()

from products.models import Product
from django.utils.text import slugify

print("Fixing product slugs...")

products = Product.objects.all()
for product in products:
    if not product.slug or product.slug.strip() == '':
        # Generate unique slug
        base_slug = slugify(product.name)
        if not base_slug:
            base_slug = f"product-{product.id}"
        
        slug = base_slug
        counter = 1
        while Product.objects.filter(slug=slug).exclude(pk=product.pk).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1
        
        product.slug = slug
        product.save()
        print(f"Updated slug for '{product.name}' -> '{slug}'")
    else:
        print(f"Product '{product.name}' already has slug: '{product.slug}'")

print(f"Processed {products.count()} products.")
print("All product slugs have been fixed!")
