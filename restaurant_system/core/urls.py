from django.urls import path
from .views import *

urlpatterns = [
    path('menu/', menu),
    path('order/', place_order),
    path('reserve/', reserve),
    path('sales/', sales),
    path('stock/', stock),
]