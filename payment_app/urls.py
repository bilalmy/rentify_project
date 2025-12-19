

from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
 path('stripe-checkout/<int:property_id>/', views.stripe_checkout, name='stripe_checkout'),
   path('success/', views.payment_success, name='success'),
   path('cancel/', views.payment_cancel, name='cancel'),
    path('owner/payments/', views.owner_payments, name='owner_payments'),
]