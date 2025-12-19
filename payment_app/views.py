from django.shortcuts import get_object_or_404, redirect, render
import stripe
from django.conf import settings
from payment_app.models import Payment
from property_app.models import Property,Application
stripe.api_key=settings.STRIPE_SECRET_KEY
from django.contrib.auth.decorators import login_required 
from accounts_app.decorator import owner_required,tenant_required
# Create your views here.

#Payment
@tenant_required
def stripe_checkout(request, property_id):
    property_obj = get_object_or_404(Property, id=property_id)
    amount = property_obj.price
    stripe_amount = int(amount * 100)  # in smallest currency unit

    tenant = request.user  # logged-in tenant

    # Create Payment record
    payment_record = Payment.objects.create(
        property=property_obj,
        tenant=tenant,
        amount=amount,
        status='Pending'
    )

    # Create Stripe session
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'pkr',
                'product_data': {'name': f'Rent for {property_obj.title}'},
                'unit_amount': stripe_amount,
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url=f'http://127.0.0.1:8000/success/?payment_id={payment_record.id}',
        cancel_url=f'http://127.0.0.1:8000/cancel/?payment_id={payment_record.id}',
    )

     # Save Stripe session ID
    payment_record.stripe_payment_intent = session.id
    payment_record.save()

    return redirect(session.url)

@tenant_required
def payment_success(request):
    payment_id = request.GET.get('payment_id')
    if not payment_id:
        return render(request, 'success.html', {'error': 'Payment ID missing'})

    # Fetch payment object
    payment = Payment.objects.get(id=payment_id)
    payment.status = 'Success'
    payment.save()
    #update status of property
    payment.property.status = 'Booked'
    payment.property.save()
    
    # Pass data to template
    context = {
        'property_name': payment.property.title,
        'amount': payment.amount,
        'currency': 'PKR',  # or payment.property.currency if you have
        'payment_status': payment.status,
        'transaction_id': payment.stripe_payment_intent,
        'customer_email': payment.tenant.email,
    }
    return render(request, 'success.html', context)

@tenant_required
def payment_cancel(request):
    payment_id = request.GET.get('payment_id')
    if payment_id:
        payment = Payment.objects.get(id=payment_id)
        payment.status = 'Failed'
        payment.save()
    return render(request, 'cancel.html')


@owner_required
def owner_payments(request):
    payments = Payment.objects.filter(property__owner=request.user).order_by('-created_at')
    return render(request, 'owner_payment.html', {'payments': payments})
