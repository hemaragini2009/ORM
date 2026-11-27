from django.db import models
from django.contrib import admin
class zomato(models.Model):
    orderid=models.IntegerField()
    ordername=models.CharField(max_length=100)
    price=models.IntegerField()
    stock=models.IntegerField()
    rating=models.FloatField()

class zomatoAdmin(admin.ModelAdmin):
    list_display=('orderid','ordername','price','stock','rating')
