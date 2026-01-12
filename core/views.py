from django.shortcuts import render
from .data import bought_cars, purchased_cars

def main_page(request):

    price = request.GET.get('price')
    company = request.GET.get('company')
    model = request.GET.get('model')

    context = {
        'bought_cars': bought_cars  
    }

    return render(request, "index.html", context)

