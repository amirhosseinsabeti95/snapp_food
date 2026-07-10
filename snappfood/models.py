from django.db import models
from django.contrib.auth.models import User

# Create your models here.
    


class Category(models.Model):
    title = models.CharField(max_length=50)
    created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class Product(models.Model): 
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    title = models.CharField(max_length=50)
    price = models.IntegerField(default=0)
    status = models.BooleanField(default=True)
    description = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)

    

    
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order = models.ForeignKey("Order", on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    quantity = models.IntegerField(default=1)
    
    
class Restaurant(models.Model):
    choices = (("Good",1), ("Normal",2), ("Bad",3))
    title = models.CharField(max_length=50)
    lat_address = models.FloatField()
    long_address = models.FloatField()
    product = models.ForeignKey(Product, on_delete=models.CASCADE) 
    status = models.BooleanField(default=True)
    score = models.CharField(max_length=7, choices=choices)
    
    
    
    @property
    def total_price(self):
        return sum(item.price * self.quantity for item in self.order.product.all())

class Order(models.Model):
    STATUS_CHOICES= (('completed','completed'),('cancel','cancel'),('pending','pending'))###
    lat_address = models.FloatField()
    long_address = models.FloatField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    
        
            