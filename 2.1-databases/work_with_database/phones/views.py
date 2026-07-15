from django.shortcuts import render, redirect, get_object_or_404
from .models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    sort_method = request.GET.get('sort', 'name')

    phones = Phone.objects.all()
    if sort_method == 'min_price':
        phones = phones.order_by('price')
    elif sort_method == 'max_price':
        phones = phones.order_by('-price')
    else:
        phones = phones.order_by('name')

    template = 'catalog.html'
    context = {
        'phones': phones,
    }
    return render(request, template, context)


def show_product(request, slug):
    phone = get_object_or_404(Phone, slug=slug)

    template = 'product.html'
    context = {
        'phone': phone,
    }
    return render(request, template, context)
