from django.urls import path
from .views import main_page, buy_page

urlpatterns = [
    path('', main_page, name="main_page"),
    path('buy/', buy_page, name="buy_page")
]