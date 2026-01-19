from django.shortcuts import render

# Create your views here.

from rest_framework import generics
from .models import UserProfile, Books
from .serializers import ItemSerializer

class BookCreate(generics.ListCreateAPIView):
    # Defines the data to use for listing and creating
    queryset = Books.objects.all()
    # Specifies which serializer to use for data conversion
    serializer_class = ItemSerializer

# class ItemRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
#     # Defines the data to use for retrieving, updating, and deleting
#     queryset = Item.objects.all()
#     serializer_class = ItemSerializer
