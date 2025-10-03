from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import profile
from .serializer import profile_serializer
from user.models import instagram_users
from user.serializer import serializer

# Create your views here.

@api_view(['GET'])
def view_own_profile(request,pk):
    user= instagram_users.objects.get(pk=pk)
    serializer = serializer(user,many=True)
    return Response(serializer.data)

@api_view(['PUT'])
def edit_profile(request,pk):
    user=instagram_users.objects.get(pk=pk)
    serializer=serializer(user,data=request.data)
    if serializer.is_valid():
      serializer.save()
      return Response({'message': 'Product updated', 'product': serializer.data},status=status.HTTP_201_CREATED)
    return Response(serializer.error_messages,status=status.HTTP_400_BAD_REQUEST)


