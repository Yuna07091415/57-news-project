from django.forms import ModelForm
from .models import Product
from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()

class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'product_type', 'quantity', 'description', 'image', 'price', 'category'] 
    
class ProfileForm(ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'product_type', 'quantity', 'description', 'image', 'price', 'category'] 

class ProfileEditForm(forms.ModelForm):
    phone = forms.CharField(max_length=20, required=False, label="Phone")

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'phone']