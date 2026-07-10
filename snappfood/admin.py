from django.contrib import admin
from .models import Order, Product, Restaurant, Category, Cart
# Register your models here.
admin.site.register(Order)
admin.site.register(Product)
admin.site.register(Restaurant)
admin.site.register(Category)
admin.site.register(Cart)


