from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .serializers import *
from rest_framework import generics
from .models import *
from rest_framework.permissions import IsAuthenticated

class BookViewSet(ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    

class LaptopListCreate(generics.ListCreateAPIView):
    queryset= LaptopView.objects.all()
    serializer_class=LaptopSerializer

class LaptopRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset=LaptopView.objects.all()
    serializer_class=LaptopSerializer

# Create your views here.
