from django.db import models


class Restaurant(models.Model):
    name = models.CharField(max_length=120)
    cuisines = models.CharField(max_length=200)
    locality = models.CharField(max_length=120)
    city = models.CharField(max_length=60)
    rating = models.CharField(max_length=10)
    cost_for_two = models.IntegerField()
    delivery_time = models.IntegerField()
    offer_text = models.CharField(max_length=80)
    is_pure_veg = models.CharField(max_length=10)
    is_top_brand = models.CharField(max_length=10)
    image_name = models.CharField(max_length=100)
    opened_date = models.DateField()

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    restaurant_id = models.IntegerField()
    restaurant_name = models.CharField(max_length=120)
    dish_name = models.CharField(max_length=120)
    category = models.CharField(max_length=60)
    price = models.IntegerField()
    is_veg = models.CharField(max_length=10)
    description = models.CharField(max_length=250)
    image_name = models.CharField(max_length=100)

    def __str__(self):
        return self.dish_name


class Review(models.Model):
    restaurant_id = models.IntegerField()
    customer_name = models.CharField(max_length=100)
    rating = models.IntegerField()
    comment = models.CharField(max_length=300)
    review_date = models.DateField()

    def __str__(self):
        return self.customer_name
