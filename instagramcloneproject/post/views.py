from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import post
from .serializer import post_serializer

# Create your views here.

api_view(['POST'])
def create_post(request):
    serializer = post_serializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



api_view(['GET'])
def view (request):
    users=post.objects.all()
    serializer= post_serializer(users,many=True)
    return Response(serializer.data)

api_view(['DELETE'])
def delete_post(request,pk):
    user=post.objects.get(pk=pk)
    user.delete()
    return Response(status=status.HTTP_200_OK)
