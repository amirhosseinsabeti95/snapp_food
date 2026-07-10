from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Category, Order, Product, User, Restaurant, Cart
from .serializers import CategorySerializer, ProductSerializer, OrderSerializer, CartSerializer
from rest_framework.generics import CreateAPIView, RetrieveDestroyAPIView
import requests

class CreateProduct(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class OrderCreateList(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    

class CartDetailView(RetrieveDestroyAPIView):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    

def payment(request):
    user = request.user
    
    
    response = payment_request("", user)
    if response.get("something", None):
        obj = Cart.objects.get(user__id = response["user_id"])
        obj.order.status = "paid"
        obj.save()

    order = Order.objects.get(order__user = user)
    delivery("",order.id)


def payment_request(url, user):
    
    payment_info = Cart.objects.get(user = user)
    
    return requests.post(
            url, json = {
            "user":payment_info.user,
            "amount":payment_info.total_price    
            }
        )
    

def delivery(url, order_id):
    order = Order.objects.get(order__id = order_id)
    
    response = requests.post(
        url, 
        json = {
            'origin':(order.restaurant.lat_address, order.restaurant.long_address,),
            'destination': (order.lat_address,  order.long_address),
            'user':  order.user,
            'order_id':order.id,
            
        }
    )
    return response
    
    
    