from rest_framework import routers
from .views import *
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r'vendors', VendorViewSet)
router.register(r'assets', AssetViewSet)
router.register(r'tickets', TicketViewSet)
router.register(r'activities', ActivityLogViewSet)
router.register(r'capex', CAPEXRequestViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
