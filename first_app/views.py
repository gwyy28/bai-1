from django.shortcuts import render, get_object_or_404

from first_app.models import *


# Create your views here.
def about(request):
    accAbout = About.objects.all()
    dict = {
        'accAbout': accAbout,
        'title': 'About',
    }
    return render(request, "about.html", context=dict)


def index(request):
    accIndex = Index.objects.all()
    dict = {
        'title': "Index",
        'accIndex': accIndex,
    }
    return render(request, "index.html", context=dict)


def blog(request):
    return render(request, "blog.html")


def contact(request):
    return render(request, "contact.html")


def shop(request):
    accShop = Shop.objects.all()
    dict = {
        'title': "Shop",
        'accShop': accShop,
    }
    return render(request, "shop.html", context=dict)


def shop_detail(request, pk):
    shop = get_object_or_404(Shop, pk=pk)
    shops = Shop.objects.all()
    dict = {
        'title': 'Shop Detail',
        'shop': shop,
        'shops': shops,
    }
    return render(request, "shop_detail.html", context=dict)


def services(request):
    return render(request, "services.html")


def cart(request, pk):
    try:
        product_in_cart = Index.objects.get(pk=pk)
    except Index.DoesNotExist:
        product_in_cart = None

    context = {
        'title': 'Cart',
        'product_in_cart': product_in_cart,
        'cart_items': [product_in_cart] if product_in_cart else [],
    }
    return render(request, "cart.html", context=context)


def checkout(request):
    return render(request, "checkout.html")


def thankyou(request):
    return render(request, "thankyou.html")
