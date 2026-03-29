#!/usr/bin/env python
import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'grocery_store.settings')
django.setup()

from products.models import Product
from django.utils.text import slugify

print("Regenerating ALL product slugs...")

products = Product.objects.all()
for product in products:
    # Always regenerate slug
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
    print(f"Generated slug for '{product.name}' -> '{slug}'")

print(f"Processed {products.count()} products.")
print("All product slugs have been regenerated!")
