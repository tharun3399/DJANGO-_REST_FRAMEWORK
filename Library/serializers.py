from rest_framework.serializers import ModelSerializer
from .models import *

class BookSerializer(ModelSerializer):
    class Meta:
        model=Book
        fields='__all__'

class LaptopSerializer(ModelSerializer):
    class Meta:
        model=LaptopView
        fields='__all__'