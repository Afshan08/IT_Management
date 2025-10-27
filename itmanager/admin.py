from django.contrib import admin
from .models import *

admin.site.register(Vendor)
admin.site.register(Asset)
admin.site.register(Ticket)
admin.site.register(ActivityLog)
admin.site.register(CAPEXRequest)
