from django.db import models
from django.contrib.auth.models import User

# 1. The Property Model
class Property(models.Model):
    # Tuple for property types
    TYPES = (
        ('LAND', 'Land'),
        ('HOUSE', 'House'),
        ('RENTAL', 'Rental Apartment'),
    )
    
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2) # e.g., 10,000,000.00
    property_type = models.CharField(max_length=10, choices=TYPES)
    location = models.CharField(max_length=100)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.price}"

# 2. The Escrow Transaction Model (The Core Feature)
class EscrowTransaction(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Waiting for Deposit'),
        ('LOCKED', 'Funds Held by App'),
        ('RELEASED', 'Funds Sent to Owner'),
        ('REFUNDED', 'Funds Returned to Buyer'),
        ('DISPUTE', 'In Dispute'),
    )

    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='purchases')
    
    # We track the amount again here just in case the property price changes later
    agreed_amount = models.DecimalField(max_digits=12, decimal_places=2)
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    
    # Timestamps to track the speed of the deal
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Escrow #{self.id} - {self.status}"