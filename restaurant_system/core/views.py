from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *
from .services import *


# 🍽️ View Menu
@api_view(['GET'])
def menu(request):
    items = MenuItem.objects.all()
    return Response(MenuItemSerializer(items, many=True).data)


# 🧾 Place Order
@api_view(['POST'])
def place_order(request):
    serializer = OrderSerializer(data=request.data)
    if serializer.is_valid():
        order = serializer.save()
        process_order(order)
        return Response({"message": "Order placed"})
    return Response(serializer.errors)


# 🪑 Reserve Table
@api_view(['POST'])
def reserve(request):
    table = Table.objects.get(id=request.data['table'])
    result = reserve_table(
        request.data['name'],
        table,
        request.data['date'],
        request.data['time']
    )
    return Response({"message": result})


# 📊 Sales Report
@api_view(['GET'])
def sales(request):
    return Response(daily_sales())


# ⚠️ Stock Alert
@api_view(['GET'])
def stock(request):
    items = low_stock_alert()
    return Response([i.item_name for i in items])