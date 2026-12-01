from django.db import models


class FoodOrder(models.Model):
    restaurant_id = models.IntegerField()
    restaurant_name = models.CharField(max_length=120)
    dish_name = models.CharField(max_length=120)
    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    delivery_address = models.CharField(max_length=250)
    quantity = models.IntegerField()
    item_price = models.IntegerField()
    total_amount = models.IntegerField()
    order_status = models.CharField(max_length=30)
    order_date = models.DateField()

    def __str__(self):
        return self.customer_name + " - " + self.dish_name
