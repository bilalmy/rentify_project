from django.shortcuts import render
from django.shortcuts import render, redirect
import stripe
from django.conf import settings
from payment_app.models import Payment
from property_app.models import Application, Property
stripe.api_key=settings.STRIPE_SECRET_KEY
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from accounts_app.decorator import owner_required,tenant_required
from django.db.models import Q

@owner_required
def owner_dashboard(request):
    properties=Property.objects.filter(owner=request.user)
    
    # Filtering using GET parameters by browser 
    property_type = request.GET.get('property_type', '')
    search = request.GET.get('search', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    if property_type:
        properties = properties.filter(property_type=property_type)
   
    if search:
        properties = properties.filter(
        Q(address__icontains=search) | Q(title__icontains=search)
    )
        
    if min_price:
        properties = properties.filter(price__gte=min_price)
    if max_price:
        properties = properties.filter(price__lte=max_price)


    new_applications=Application.objects.filter(status='pending',property__owner=request.user).count()

    context={
        'new_applications':new_applications,
        'properties':properties
    }
        
    return render(request, 'owner_dashboard.html',context)


@tenant_required
def tenant_dashboard(request):
    # Default: all properties
    properties = Property.objects.all()

    # Filtering using GET parameters by browser 
    property_type = request.GET.get('property_type', '')
    search = request.GET.get('search', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    if property_type:
        properties = properties.filter(property_type=property_type)
   

    if search:
        properties = properties.filter(
        Q(address__icontains=search) | Q(title__icontains=search)
    )
  # OR address__icontains
    if min_price:
        properties = properties.filter(price__gte=min_price)
    if max_price:
        properties = properties.filter(price__lte=max_price)

    return render(request, 'Tenant_dashboard.html', {'properties': properties})



#profile

def profile(request):
    user = request.user

    if request.method == 'POST':
        
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        profile_pic = request.FILES.get('profile_pic')

        user.username = username
        user.email = email
        user.phone_number = phone

        if password:
            user.set_password(password)
            update_session_auth_hash(request, user)  # <-- Keep user logged in

        if profile_pic:
            user.profile_pic = profile_pic

        user.save()
        messages.success(request, "Profile updated successfully!")

        return redirect('profile')  # <-- FIX HERE

    return render(request, 'profile.html', {'user': user})


#tenant properties
@tenant_required
def tenant_properties(request):
    tenant = request.user
    # Propeties which tenant has successful payments (booked)
    booked_property = Payment.objects.filter(tenant=tenant, status='Success')
    
    return render(request, 'tenant_properties.html', {'booked_properties':booked_property})