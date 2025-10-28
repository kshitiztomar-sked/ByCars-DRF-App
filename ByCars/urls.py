
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from  Cars.views import CarsModelViewset,BrandModelViewset

router = DefaultRouter()

router.register('ByCars',CarsModelViewset)
router.register('ByBrand',BrandModelViewset)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include(router.urls))
]


