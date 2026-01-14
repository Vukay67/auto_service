from django.shortcuts import render
from .data import buy_car

def main_page(request):
    from .data import cars

    search_price = request.GET.get('price')
    search_model = request.GET.get('model')
    search_company = request.GET.get('company')

    if search_price == "": search_price = None

    if search_price is not None:
        cars = list(filter(lambda item: item['price'] == int(search_price), cars))

    if search_model is not None:
        cars = list(filter(lambda item: search_model.lower() == item['model'].lower(), cars))

    if search_company is not None:
        cars = list(filter(lambda item: item['company'] == search_company, cars))
        
    context = {
        'cars': cars  
    }

    return render(request, "index.html", context)


def buy_page(request):
    from .data import cars, bought_cars

    if request.method == "POST":
        search_company = request.POST.get('company')
        search_model = request.POST.get('model')
        search_color = request.POST.get('color')
        search_price = request.POST.get('price')
        search_mileage = request.POST.get('mileage')

    if search_price == "": search_price = None
    if search_mileage == "": search_mileage = None

    if search_company is not None:
        cars = list(filter(lambda item: item['company'] == search_company, cars))    

    if search_model is not None:
        cars = list(filter(lambda item: search_model.lower() == item['model'].lower(), cars))

    if search_color is not None:
        cars = list(filter(lambda item: search_color.lower() == item['color'].lower(), cars))

    if search_price is not None:
        cars = list(filter(lambda item: item['price'] == int(search_price), cars))

    if search_mileage is not None:
        cars = list(filter(lambda item: item['price'] == int(search_mileage), cars))

    if request.method == "POST":
        company = request.POST.get('company')
        model = request.POST.get('model')
        color = request.POST.get('color')
        price = request.POST.get('price')
        mileage = request.POST.get('mileage')

        buy_car = {
            'id': id,
            'company': company,
            'model': model, 
            'color': color,
            'buy_price': price,
            'mileage': mileage,
        }

        bought_cars.append(buy_car)

    context = {
        'cars': cars,
        'bought_cars': bought_cars
    }

    return render(request, "buy.html", context)
