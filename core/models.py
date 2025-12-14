from django.db import models
from django.contrib.auth.models import User
# Restaurant
# User
# Rating

class Restaurant(models.Model):

    class TypeChoices(models.TextChoices):
        INDIAN = 'IN','Indian'
        PERSIAN = 'FA','Farsi'
        CHINESE = 'CH','Chinese'
        OTHER = 'OT','Other'



    name = models.CharField(max_length=100)
    website = models.URLField(default='')
    data_opened = models.DateField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    restaurant_type = models.CharField(max_length=2,choices=TypeChoices.choices)# type: ignore

    def __str__(self):
        return self.name

class Rating(models.Model):
    # CASCADE means , when you delete an item,you want to delete any related child as well
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    rating= models.PositiveIntegerField()

    def __str__(self):
        return self.rating

class Sale(models.Model):
    restaurant = models.ForeignKey(Restaurant,on_delete=models.SET_NULL,null=True)
    income = models.DecimalField(max_digits=8,decimal_places=2)
    datetime = models.DateTimeField()
