from django.contrib import admin
from .models import CustomUser, Category, Product
# Register your models here.
admin.site.register(CustomUser) 
admin.site.register(Category)  

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'product_type', 'quantity', 'price', 'category', 'created_at') 
    list_filter = ('product_type', 'category') 
    search_fields = ('name', 'description') 

admin.site.register(Product, ProductAdmin)