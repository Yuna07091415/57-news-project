from django.shortcuts import render, get_object_or_404
from .models import Yangilik, Product
# Create your views here.
def detail_page(request):
    yangiliklar = Yangilik.objects.all()
    context = {
        'yangiliklar': yangiliklar
    }
    return render(request, 'uzbekistan.html', context)

def detail_page(request, id):
    yangilik = Yangilik.objects.get(id=id)
    yangilik.views += 1
    yangilik.save()
    context = {
        'yangilik': yangilik
    }
    return render(request, 'detail.html', context)


def world(request):
    return render(request, 'world.html')

def sport(request):
    return render(request, 'sport.html')

def products_view(request):
    products = Product.objects.all()
    context = {
        'products': products
    } 
    return render(request, 'products.html', context)

def products_detail(request):
    product = Product.objects.all()
    context = {
        'product': product
    } 
    return render(request, 'detail.html', context)

def products_detail(request, id):
    # Bu yerda 'id' argumenti URL dan kelayotgan raqamni tutib oladi
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', {'product': product})