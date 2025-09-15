from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('sku', 'name', 'category', 'price', 'stock_qty', 'status')
    search_fields = ('name', 'sku', 'category') 
    list_filter = ('category', 'status')
    ordering = ('name',)
    list_per_page = 20
