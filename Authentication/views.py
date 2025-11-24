from django.shortcuts import render
from .models import *
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import authenticate

class UserCreate(APIView):
    def post(self, request):
        username=request.data.get('username')
        password=request.data.get('password')
        phone_num=request.data.get('phone_num')
        user=User.objects.create_user(username=username, phone_num=phone_num)
        user.set_password(password)
        user.save()
        return Response("User created successfully")
    
class UserView(APIView):
    def post(self, request):
        username=request.data.get('username')
        password=request.data.get('password')
        user=authenticate(username=username, password=password)
        if user:
            return Response("Authentication successful")
        else:
            return Response("Invalid credentials")

# Create your views here.
