from django.contrib import admin
from .models import FoodOrder


class FoodOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'restaurant_name', 'dish_name', 'quantity', 'total_amount', 'order_status', 'order_date')
    search_fields = ('customer_name', 'restaurant_name', 'dish_name', 'phone')
    list_filter = ('order_status', 'order_date')


admin.site.register(FoodOrder, FoodOrderAdmin)
