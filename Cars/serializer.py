from rest_framework import serializers
from .models import Brands, Cars


class CarsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cars
        fields = ['id','modelname','brand','varients','starting_price','car_type','launch_year','features']
        
        
class BrandSerializer(serializers.ModelSerializer):
    models = CarsSerializer(many = True, read_only = True)
    class Meta:
        model = Brands
        fields = ['id','brandname','established_year','country','headquarter','parent_Organization','models']
        