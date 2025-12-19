from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator
from accounts_app.models import User


#property model
class Property(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role_owner': True})

    PROPERTY_TYPES = [
        ('Flat', 'Flat'),
        ('House', 'House'),
        ('Shop', 'Shop'),
        ('Room', 'Room'),
        ('Office', 'Office'),
    ]

    title = models.CharField(max_length=100, verbose_name='Enter title of Property')
    description = models.CharField(max_length=1000, verbose_name='Enter Details of Property')
    price = models.IntegerField(verbose_name='Enter Rent/Month Price of Property')
    address = models.CharField(max_length=100, verbose_name='Enter address of Property')
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES, verbose_name='Select Type of Property')
    image = models.ImageField(upload_to='property_images/', blank=True, null=True)
    date_posted = models.DateTimeField(auto_now_add=True)
        # Status
    status = models.CharField(
        max_length=20,
        choices=[
            ('available', 'Available'),
            ('booked', 'Booked'),
              ('pending', 'Pending'),
        ],
        default='available'
    )

    
    def __str__(self):
        return self.title
   


# Application Model
class Application(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )

    tenant = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_applications'
    )

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )

    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.tenant.username} → {self.property.title} ({self.status})"


