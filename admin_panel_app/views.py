from django.shortcuts import redirect, render
from django.shortcuts import get_object_or_404
from accounts_app.models import User
from django.contrib import messages
from payment_app.models import Payment
from property_app.models import Property
from accounts_app.decorator import admin_required

@admin_required
def admin_dashboard(request):
    total_tenants=User.objects.filter(role_owner=False).count()
    total_owners=User.objects.filter(role_owner=True).count()
    total_properties=Property.objects.all().count()
    total_payments=Payment.objects.all().count()
    context = {
        'total_owners':total_owners,
'total_tenants' : total_tenants - 1 ,
'total_properties' : total_properties,
'total_payments' : total_payments
    } 
    return render(request, "admin_dashboard.html",context)

@admin_required
def users(request):
    tenants=User.objects.filter(role_owner=False , is_admin=False)
    owners=User.objects.filter(role_owner=True)
    context = {
        'tenants': tenants,
        'owners': owners
    }
    return render(request,'user_management/users.html',context)


@admin_required
def deleteUser(request,id):
    user = get_object_or_404(User, id=id) 
    user.delete()  
    return redirect('users')


@admin_required
def editUser(request, id):
    user_to_edit = get_object_or_404(User, id=id)  # Get the user to edit 
    
    if request.method == 'POST':
        # Get updated data from the form
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        profile_pic = request.FILES.get('profile_pic')
        role = request.POST.get('role')

        # Update the user data
        user_to_edit.username = username
        user_to_edit.email = email
        user_to_edit.phone_number = phone


        # Update profile picture if provided
        if profile_pic:
            user_to_edit.profile_pic = profile_pic

        # Update role (owner/tenant) based on radio button value
        if role == "Owner":
            user_to_edit.role_owner = True
        else:
            user_to_edit.role_owner = False

        # Save the updated user data
        user_to_edit.save()

        messages.success(request, "User updated successfully!")

        # Redirect to the users list or a relevant page after saving
        return render(request, 'user_management/edit_user.html', {'user_to_edit': user_to_edit})

    else:
        # For GET request, render the edit form with the user's data
        return render(request, 'user_management/edit_user.html', {'user_to_edit': user_to_edit})
    
#properites
@admin_required
def all_properties(request):
    all_properties=Property.objects.all()
    return render(request,'property_management/properties.html',{'properties':all_properties})


#paymants
@admin_required
def all_payments(request):
    all_payments=Payment.objects.all()
    return render(request,'payment_management/all_payments.html',{'payments':all_payments}) 