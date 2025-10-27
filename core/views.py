from rest_framework import viewsets
from itmanager.models import *
from .serializers import *

class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer

class AssetViewSet(viewsets.ModelViewSet):
    queryset = Asset.objects.all()
    serializer_class = AssetSerializer

class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer

class ActivityLogViewSet(viewsets.ModelViewSet):
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer

class CAPEXRequestViewSet(viewsets.ModelViewSet):
    queryset = CAPEXRequest.objects.all()
    serializer_class = CAPEXRequestSerializer
