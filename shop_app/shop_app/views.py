from django.shortcuts import render, redirect, get_object_or_404
from .models import CustomUser, Product
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
# from .forms import CustomUserForm
from .forms import ProductForm, ProfileEditForm
from django.contrib.auth.forms import UserChangeForm
# Create your views here.
def home(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'index.html', context)

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        phone = request.POST['phone']
        user = CustomUser.objects.create_user(username=username, password=password, phone=phone)
        user.save()
        return redirect('login')
    return render(request, 'register.html')

def login_page(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')

def logout_page(request):
    logout(request)
    return redirect('home')

def home(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'detail.html', {'product': product}) 

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form}) 

def profile_views(request):
    return render(request, 'profile.html') 

def edit_profile(request):
    form = ProfileEditForm() 
    return render(request, 'edit_profile.html', {'form': form})

def edit_profile(request):
    if request.method == 'POST':
        form = UserChangeForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserChangeForm(instance=request.user) # <--- Aynan User formasi bo'lishi shart
        
    return render(request, 'edit_profile.html', {'form': form}) 

@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileEditForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')  # Profil ko'rish sahifasiga qaytarish
    else:
        form = ProfileEditForm(instance=request.user)
        
    return render(request, 'edit_profile.html', {'form': form})