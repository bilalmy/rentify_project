from django.db import models

from property_app.models import Property
from accounts_app.models import User
#Payment
class Payment(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    tenant = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tenant_payments',limit_choices_to={'role_owner':False})
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50, default='Pending')  # Pending, Success, Failed
    stripe_payment_intent = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.tenant} - {self.property.title} - {self.amount} - {self.status}"