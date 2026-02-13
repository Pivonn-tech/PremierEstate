from django.contrib import admin
from .models import Property, EscrowTransaction

admin.site.register(Property)
admin.site.register(EscrowTransaction)