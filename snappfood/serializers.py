from rest_framework.serializers import ModelSerializer
from .models import Category, Order, Product, User, Restaurant, Cart

class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
       ]


class CategorySerializer(ModelSerializer):
    class Meta :
        model = Category
        fields = "__all__"
        
class ProductSerializer(ModelSerializer):
    class Meta :
        model = Product
        fields = '__all__'
        

class OrderSerializer(ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Order
        fields = [
            'lat_address',
            'long_address',
            'product',
            'user',
            'restaurant',
        ]
        
class CartSerializer(ModelSerializer):
    class Meta :
        model = Cart
        fields = "__all__"