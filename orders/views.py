from datetime import date
from django.shortcuts import render, redirect
from restaurants.models import Restaurant, MenuItem
from .models import FoodOrder


def order_list(request):
    search_customer = request.GET.get('customer', '').strip()
    status_filter = request.GET.get('status', '').strip()

    orders = FoodOrder.objects.all().order_by('-id')

    if search_customer:
        orders = orders.filter(customer_name__icontains=search_customer)

    if status_filter == 'active':
        orders = orders.exclude(order_status='Cancelled')
    elif status_filter:
        orders = orders.filter(order_status=status_filter)

    context = {
        'orders': orders,
        'order_count': orders.count(),
        'latest_order': orders.first(),
        'oldest_order': orders.last(),
        'search_customer': search_customer,
        'status_filter': status_filter,
    }
    return render(request, 'orders/order_list.html', context)


def place_order(request, restaurant_id, item_id):
    restaurant = Restaurant.objects.get(id=restaurant_id)
    menu_item = MenuItem.objects.get(id=item_id)
    error_message = ''

    if request.method == 'POST':
        customer_name = request.POST.get('customer_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        delivery_address = request.POST.get('delivery_address', '').strip()
        quantity_str = request.POST.get('quantity', '1').strip()

        if not customer_name or not phone or not delivery_address:
            error_message = 'Please enter your name, phone number, and delivery address.'
        elif not phone.isdigit() or len(phone) != 10:
            error_message = 'Please enter a valid 10-digit mobile number.'
        elif not quantity_str.isdigit() or int(quantity_str) < 1:
            error_message = 'Quantity must be at least 1.'
        else:
            quantity = int(quantity_str)
            total_amount = menu_item.price * quantity
            new_order = FoodOrder.objects.create(
                restaurant_id=restaurant.id,
                restaurant_name=restaurant.name,
                dish_name=menu_item.dish_name,
                customer_name=customer_name,
                phone=phone,
                delivery_address=delivery_address,
                quantity=quantity,
                item_price=menu_item.price,
                total_amount=total_amount,
                order_status='Confirmed',
                order_date=date.today(),
            )
            return redirect('order_success', order_id=new_order.id)

    context = {
        'restaurant': restaurant,
        'menu_item': menu_item,
        'error_message': error_message,
    }
    return render(request, 'orders/place_order.html', context)


def order_success(request, order_id):
    order = FoodOrder.objects.get(id=order_id)
    return render(request, 'orders/order_success.html', {'order': order})


def cancel_order(request, order_id):
    if request.method == 'POST':
        order = FoodOrder.objects.get(id=order_id)
        order.order_status = 'Cancelled'
        order.save()
    return redirect('order_list')
