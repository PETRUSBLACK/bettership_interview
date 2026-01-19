from django.shortcuts import render

# Create your views here.

from rest_framework import generics
from .models import UserProfile, Books
from .serializers import ItemSerializer

class BookCreate(generics.ListCreateAPIView):

    queryset = Books.objects.all()
    serializer_class = ItemSerializer

# class ItemRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
#     # Defines the data to use for retrieving, updating, and deleting
#     queryset = Item.objects.all()
#     serializer_class = ItemSerializer
