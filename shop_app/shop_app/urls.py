from django.urls import path
from .views import home, register, login_page, logout_page, product_detail, add_product, profile_views, edit_profile

urlpatterns = [
    path('', home, name='home'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('register/', register, name='register'),
    path('login/', login_page, name='login'),
    path('logout/', logout_page, name='logout'),
    path('add_product/', add_product, name='add_product'),
    path('profile/', profile_views, name='profile'),
    path('profile/edit/', edit_profile, name='edit_profile'), 
]