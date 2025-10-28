from django.shortcuts import render
from rest_framework import viewsets
from .models import Cars, Brands
from .serializer import CarsSerializer, BrandSerializer
from rest_framework import  filters
from .permissions import IsAdminOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from  rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated
from .pagination import CustomPagination



# Create your views here.

class CarsModelViewset(viewsets.ModelViewSet):
    queryset = Cars.objects.all()
    serializer_class = CarsSerializer
    permission_classes =[IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['brand','starting_price','car_type']
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]
    pagination_class = [CustomPagination]
    
class BrandModelViewset(viewsets.ModelViewSet):
    queryset = Brands.objects.all()
    serializer_class = BrandSerializer
    permission_classes =[IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['brandname']
    search_fields = ['brandname', 'modelname', 'features']
    ordering_fields = ['price', 'launch_year', 'brandname']
    authentication_classes = [BasicAuthentication]
    pagination_class = [CustomPagination]
    
    


