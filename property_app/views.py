from django.shortcuts import render, redirect,HttpResponse,get_object_or_404

from accounts_app.models import User
from payment_app.models import Payment
from .models import Application, Property
from django.contrib.auth import authenticate,login as django_login,logout 
from django.contrib.auth.decorators import login_required 
from .forms import  PropertyForm
import stripe
from django.conf import settings
stripe.api_key=settings.STRIPE_SECRET_KEY
from django.contrib import messages
from django.core.mail import EmailMessage
from django.contrib import messages
from accounts_app.decorator import admin_or_owner_required,owner_required,tenant_required

#Properties ( Owner CRUD )

@owner_required
def add_property(request):
    if request.method=='POST':
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            property = form.save(commit=False)
            property.owner = request.user  # link property with the logged-in owner
            property.save()
            return redirect('owner_dashboard')  # after saving, go back to dashboard
    else:
        form = PropertyForm()
        return render(request, 'add_property.html', {'form': form})


@admin_or_owner_required
def  delete_property(request,id):
    user=request.user
    property=get_object_or_404(Property,id=id)
    property.delete()
    if user.is_admin:
       return redirect('all_properties')
    else:
        return redirect('owner_dashboard')



@admin_or_owner_required
def edit_property(request,id):
    user=request.user
    property=get_object_or_404(Property,id=id)
    if request.method=='POST':
        form=PropertyForm(request.POST,request.FILES,instance=property)
        if form.is_valid():
            form.save()
            if user.is_admin:
              return redirect('all_properties')
            else:
              return redirect('owner_dashboard')
    else:
        form=PropertyForm(instance=property)
        return render(request,'edit_property.html',{'form':form})
    




#  Tenant 
def property_details(request, id):
    property = get_object_or_404(Property, id=id)
   
    application = None
    latest_payment = None

    if not request.user.role_owner:
        # Latest application for this property
        application = Application.objects.filter(
            tenant=request.user,
            property=property
        ).order_by('-applied_at').first()

        # Latest successful payment
        latest_payment = Payment.objects.filter(
            tenant=request.user,
            property=property,
            status__iexact='Success'
        ).order_by('-created_at').first()

    context = {
        'property': property,
        'application': application,
        'payment': latest_payment,  # use 'payment' in template
    }
    return render(request, 'property_details.html', context)


#Applicaruib
@tenant_required
def apply_property(request, id):
    property = get_object_or_404(Property, id=id)

    # ✅ Create application
    Application.objects.create(
        property=property,
        tenant=request.user,
        owner=property.owner
    )
    
    messages.success(
        request,
        "Application submitted successfully. Waiting for owner approval."
    )
    return redirect('property_details', id)

@tenant_required
def tenant_applications(request):
    applications = Application.objects.filter(tenant=request.user).order_by('-applied_at')
    return render(request, 'tenant_applications.html', {'applications': applications})


@owner_required
def owner_applications(request):
    applications = Application.objects.filter(owner=request.user).order_by('-applied_at')
    return render(request, 'owner_application.html', {'applications': applications})

@owner_required
def approve_application(request, id):
    app = get_object_or_404(Application, id=id, owner=request.user)
    app.status = 'Approved'
    app.property.status = 'Pending'
    app.property.save()
    app.save()
    messages.success(request, f"Application of {app.tenant.username} approved!")
    return redirect('owner_applications')

@owner_required
def reject_application(request, id):
    app = get_object_or_404(Application, id=id, owner=request.user)
    app.status = 'Rejected'
    app.save()
    messages.info(request, f"Application of {app.tenant.username} rejected ")
    return redirect('owner_applications')
