from django.contrib import admin
from .models import Restaurant, MenuItem, Review


class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'locality', 'city', 'rating', 'cost_for_two', 'delivery_time', 'is_pure_veg')
    search_fields = ('name', 'cuisines', 'locality')
    list_filter = ('city', 'is_pure_veg', 'is_top_brand')


class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'dish_name', 'restaurant_name', 'category', 'price', 'is_veg')
    search_fields = ('dish_name', 'restaurant_name', 'category')
    list_filter = ('category', 'is_veg')


class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'restaurant_id', 'customer_name', 'rating', 'review_date')
    search_fields = ('customer_name', 'comment')
    list_filter = ('rating', 'review_date')


admin.site.register(Restaurant, RestaurantAdmin)
admin.site.register(MenuItem, MenuItemAdmin)
admin.site.register(Review, ReviewAdmin)
