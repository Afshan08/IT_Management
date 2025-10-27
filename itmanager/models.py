from django.db import models
from django.conf import settings
from django.utils import timezone
import uuid

User = settings.AUTH_USER_MODEL

class Location(models.Model):
    name = models.CharField(max_length=150)
    address = models.TextField(blank=True)
    code = models.CharField(max_length=30, blank=True, null=True)

class Vendor(models.Model):
    name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=150, blank=True)
    contact_email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    notes = models.TextField(blank=True)

class Asset(models.Model):
    ASSET_TYPE = (('server','Server'),('network','Network Device'),('pc','PC/Workstation'),('license','License'),('other','Other'))
    name = models.CharField(max_length=200)
    asset_type = models.CharField(max_length=30, choices=ASSET_TYPE)
    serial = models.CharField(max_length=200, blank=True, null=True)
    model = models.CharField(max_length=200, blank=True)
    purchase_date = models.DateField(null=True, blank=True)
    purchase_cost = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    vendor = models.ForeignKey(Vendor, null=True, blank=True, on_delete=models.SET_NULL)
    location = models.ForeignKey(Location, null=True, blank=True, on_delete=models.SET_NULL)
    warranty_until = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

class Ticket(models.Model):
    STATUS = (('open','Open'),('in_progress','In Progress'),('resolved','Resolved'),('closed','Closed'))
    PRIORITY = (('low','Low'),('medium','Medium'),('high','High'),('critical','Critical'))
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(User, related_name='tickets_created', on_delete=models.SET_NULL, null=True)
    assigned_to = models.ForeignKey(User, related_name='tickets_assigned', on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=30, choices=STATUS, default='open')
    priority = models.CharField(max_length=20, choices=PRIORITY, default='medium')
    related_asset = models.ForeignKey(Asset, null=True, blank=True, on_delete=models.SET_NULL)
    tags = models.CharField(max_length=255, blank=True)
    time_spent_hours = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    attachments = models.FileField(upload_to='ticket_attachments/', null=True, blank=True)

class ActivityLog(models.Model):
    CATEGORY = (('support','Support'),('vendor','Vendor'),('negotiation','Negotiation'),('backup','Backup'),('visit','Visit'),('meeting','Meeting'),('project','Project'),('other','Other'))
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    date = models.DateField(default=timezone.now)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    category = models.CharField(max_length=50, choices=CATEGORY)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    duration_minutes = models.PositiveIntegerField(default=0)
    related_ticket = models.ForeignKey(Ticket, null=True, blank=True, on_delete=models.SET_NULL)
    related_vendor = models.ForeignKey(Vendor, null=True, blank=True, on_delete=models.SET_NULL)
    related_asset = models.ForeignKey(Asset, null=True, blank=True, on_delete=models.SET_NULL)
    capex_amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    opex_amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    negotiation_before = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    negotiation_after = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    attachments = models.FileField(upload_to='activity_attachments/', null=True, blank=True)

class CAPEXRequest(models.Model):
    STATUS = (('draft','Draft'),('submitted','Submitted'),('approved','Approved'),('rejected','Rejected'))
    title = models.CharField(max_length=255)
    requested_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    justification = models.TextField()
    status = models.CharField(max_length=30, choices=STATUS, default='draft')
    vendor = models.ForeignKey(Vendor, null=True, blank=True, on_delete=models.SET_NULL)
    asset = models.ForeignKey(Asset, null=True, blank=True, on_delete=models.SET_NULL)
    approved_at = models.DateTimeField(null=True, blank=True)
    approved_by = models.ForeignKey(User, related_name='capex_approver', null=True, blank=True, on_delete=models.SET_NULL)
