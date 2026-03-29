from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Category, Product, Sale, StockMovement


class ProductListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    template_name = 'products/product_form_simple.html'
    fields = ['name', 'description', 'price', 'category', 'image', 'status', 'stock_quantity', 'barcode']
    success_url = reverse_lazy('products:list')
    
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        # Generate unique slug if not provided
        if not form.instance.slug:
            from django.utils.text import slugify
            base_slug = slugify(form.instance.name)
            slug = base_slug
            counter = 1
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            form.instance.slug = slug
        return super().form_valid(form)


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    template_name = 'products/product_form_simple.html'
    fields = ['name', 'description', 'price', 'category', 'image', 'status', 'stock_quantity', 'barcode']
    success_url = reverse_lazy('products:list')


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'products/product_confirm_delete.html'
    success_url = reverse_lazy('products:list')


class CategoryListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = 'products/category_list.html'
    context_object_name = 'categories'


class CategoryDetailView(LoginRequiredMixin, DetailView):
    model = Category
    template_name = 'products/category_detail.html'
    context_object_name = 'category'


class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    template_name = 'products/category_form_simple.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('products:category_list')


class CategoryUpdateView(LoginRequiredMixin, UpdateView):
    model = Category
    template_name = 'products/category_form_simple.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('products:category_list')


class CategoryDeleteView(LoginRequiredMixin, DeleteView):
    model = Category
    template_name = 'products/category_confirm_delete.html'
    success_url = reverse_lazy('products:category_list')


class SaleListView(LoginRequiredMixin, ListView):
    model = Sale
    template_name = 'products/sale_list.html'
    context_object_name = 'sales'


class SaleCreateView(LoginRequiredMixin, CreateView):
    model = Sale
    template_name = 'products/sale_form.html'
    fields = ['product', 'quantity', 'unit_price', 'customer_name', 'customer_phone', 'payment_method']
    success_url = reverse_lazy('products:sale_list')


class StockMovementListView(LoginRequiredMixin, ListView):
    model = StockMovement
    template_name = 'products/stock_movement_list.html'
    context_object_name = 'stock_movements'


class StockMovementCreateView(LoginRequiredMixin, CreateView):
    model = StockMovement
    template_name = 'products/stock_movement_form.html'
    fields = ['product', 'movement_type', 'quantity', 'reason']
    success_url = reverse_lazy('products:stock_list')
