from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import instagram_users
from .serializer import serializer

# Create your views here.
@api_view(['POST'])
def create_user(request):
    user_name=request.data.get('user_name')

    if instagram_users.objects.filter(user_name==user_name).exists():
        return Response({'error':'user name is already exists'},status=status.HTTP_400_BAD_REQUEST)
    serializer=serializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def login_user(request):
    user_name = request.data.get('user_name')
    password = request.data.get('password')
  
    try:
        user =instagram_users.object.get(user_name==user_name and password==password)
        serializer=serializer(user)
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    except instagram_users.DoesNotExist:
        return Response({'error':'user name not exist'},status=status.HTTP_401_UNAUTHORIZED)