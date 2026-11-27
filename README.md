# Ex02 Django ORM Web Application
## Date: 27-11-2026
## Reference no: 26014761

## AIM
To develop a Django Application to store and retrieve data from a E-Commerce Website Database for Amazon or Flipkart using Object Relational Mapping(ORM).


## ENTITY RELATIONSHIP DIAGRAM



## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
```
admin.py

from django.contrib import admin
from .models import zomato,zomatoAdmin
admin.site.register(zomato,zomatoAdmin)

models.py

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
```


## OUTPUT

![alt text](<Screenshot 2026-11-27 112316.png>)

## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
