from .models import Order, Inventory, Reservation
from django.db.models import Sum


def process_order(order):
    for item in order.items.all():
        inventory = Inventory.objects.get(item_name=item.menu_item.name)
        inventory.quantity -= item.quantity
        inventory.save()

    order.status = "Completed"
    order.save()


def is_table_available(table, date, time):
    return not Reservation.objects.filter(
        table=table,
        date=date,
        time=time
    ).exists()


def reserve_table(name, table, date, time):
    if is_table_available(table, date, time):
        Reservation.objects.create(
            name=name,
            table=table,
            date=date,
            time=time
        )
        return "Reserved"
    return "Not Available"


def daily_sales():
    return Order.objects.filter(status="Completed").aggregate(
        total=Sum('items__menu_item__price')
    )


def low_stock_alert():
    return Inventory.objects.filter(quantity__lt=5)