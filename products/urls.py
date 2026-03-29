from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.ProductListView.as_view(), name='list'),
    path('create/', views.ProductCreateView.as_view(), name='create'),
    path('product/<slug:slug>/', views.ProductDetailView.as_view(), name='detail'),
    path('product/<slug:slug>/update/', views.ProductUpdateView.as_view(), name='update'),
    path('product/<slug:slug>/delete/', views.ProductDeleteView.as_view(), name='delete'),
    
    # Category URLs
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('categories/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('category/<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('category/<slug:slug>/update/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('category/<slug:slug>/delete/', views.CategoryDeleteView.as_view(), name='category_delete'),
    
    # Sale URLs
    path('sales/', views.SaleListView.as_view(), name='sale_list'),
    path('sales/create/', views.SaleCreateView.as_view(), name='sale_create'),
    
    # Stock URLs
    path('stock/', views.StockMovementListView.as_view(), name='stock_list'),
    path('stock/add/', views.StockMovementCreateView.as_view(), name='stock_add'),
]
