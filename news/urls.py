from django.urls import path 
from .views import products_view 
from . import views 

urlpatterns = [
    path('products/', products_view, name='products'), 
    path('products/<int:id>/', views.products_detail, name='p_detail') 
]  