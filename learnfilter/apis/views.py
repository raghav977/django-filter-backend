from django.shortcuts import render
from rest_framework import generics
from apis.models import Product,Manufacturer
from apis.serializers import ProductSerializers
from django_filters.rest_framework import DjangoFilterBackend
from apis.filters import CustomProductFilter


from datetime import date
# Create your views here.

class ProductList(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    filter_backends = [DjangoFilterBackend]
    filterset_class = CustomProductFilter
    


