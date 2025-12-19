from django.shortcuts import render
from django.contrib.auth import authenticate,login as django_login,logout 
from django.shortcuts import render, redirect
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from accounts_app.models import User
from .utils import email_verification_token  # token generator
from django.contrib.sites.shortcuts import get_current_site
from django.contrib.auth.tokens import default_token_generator
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate
from django.contrib import messages

  
#Authentication

def home(request):
    
    if not request.user.is_authenticated:
        return render(request,'my_home.html')

    if request.user.is_admin :
        return redirect('admin_dashboard')
    

    if request.user.role_owner:
        return redirect('owner_dashboard')
    
    
    if not request.user.role_owner:
        return redirect('tenant_dashboard')
    
    

def activateEmail(request, user, to_email):
    mail_subject = 'Activate your account'
    
    #ye email link create kry ga or send kry ga 
    message = render_to_string('verify_email.html', {
        'user': user,
        'domain': get_current_site(request).domain,#jis site pr chaly ga 
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),#encode user id
        'token': email_verification_token.make_token(user),#only 1 time token used
        'protocol': 'https' if request.is_secure() else 'http'
    })
    
    email = EmailMessage(mail_subject, message, to=[to_email])
    email.content_subtype = "html"
    try:
        email.send()
        messages.success(request, f"Dear {user.username}, please check your email ({to_email}) for the activation link.")
    except Exception as e:
        messages.error(request, f"Failed to send email to {to_email}. Error: {e}")



def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and email_verification_token.check_token(user, token):
        user.is_active = True
        user.save()
        return redirect("login")
    else:
        return render(request, "activation_invalid.html")
#Signup
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        phone_number = request.POST['phone']
        password = request.POST['password']
        role = request.POST.get('owner', False)

        if role == 'on':
            role_owner = True
        else:
            role_owner = False

        email_exists = User.objects.filter(email=email).exists()
        username_exists = User.objects.filter(username=username).exists()

        if email_exists:
            return render(request, 'signUp.html', {'error': 'Email already used.'})
        elif username_exists:
            return render(request, 'signUp.html', {'error': 'Username already used.'})
        else:
            newUser = User.objects.create_user(
                username=username,
                password=password,
                email=email,
                role_owner=role_owner,
                phone_number=phone_number,
                is_active=False #by default in django
            )
           
            activateEmail(request, newUser, newUser.email)

           # Instead of redirecting to login directly:
            return render(request, 'check_your_email.html', {'email': email})

    else:
        return render(request, 'signUp.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        login_as_admin = request.POST.get('login_as_admin')  # checkbox

        user = authenticate(request, username=username, password=password)

        if user is not None:
            django_login(request, user)  # always log in

            # ✅ Superuser / Admin login
            if user.is_superuser:
                if login_as_admin:  # checkbox ticked
                    return redirect('admin_dashboard')
                else:  # checkbox not ticked → optional: show warning or redirect home
                    messages.warning(request, "Trying Logged in as superuser but admin checkbox not selected.")
                    return redirect('login')  # or redirect home
#owner login
            if user.role_owner:
                if not login_as_admin:  # owner logging in normally
                    return redirect('owner_dashboard')
                else:  # owner ticked admin checkbox → forbidden
                    messages.error(request, "No Admin Found.")
                    return redirect('login')

#tenant login
            if  not user.role_owner:
                if not login_as_admin:  # owner logging in normally
                    return redirect('tenant_dashboard')
                else:  # owner ticked admin checkbox → forbidden
                    messages.error(request, "No Admin Found.")
                    return redirect('login')

        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    # GET request → render login form
    return render(request, 'login.html')


#Logout
def logout_view(request):
    logout(request)
    return redirect('login')



# Forgot Password - Send Reset Link
def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if User.objects.filter(email=email).exists():
            user = User.objects.get(email=email)
            mail_subject = 'Reset your password'
            message = render_to_string('password_reset_email.html', {
                'user': user,
                'domain': get_current_site(request).domain,
                'uidb64': urlsafe_base64_encode(force_bytes(user.pk)),
                'token': default_token_generator.make_token(user),
                'protocol': 'https' if request.is_secure() else 'http'
            })
            email_message = EmailMessage(mail_subject, message, to=[email])
            email_message.content_subtype = "html"
            email_message.send()
            messages.success(request, f'Password reset link sent to {email}')
            return render(request, 'check_your_pass_email.html', {'email': email})
        else:
            messages.error(request, "No user with this email exists.")
    return render(request, 'forgot_password.html')


# Reset Password View
def reset_password(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        if request.method == 'POST':
            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')
            if password != confirm_password:
                messages.error(request, "Passwords do not match!")
            else:
                user.set_password(password)
                user.save()
                messages.success(request, "Password has been reset successfully!")
                return redirect('login')
        return render(request, 'reset_password.html', {'validlink': True})
    else:
        return render(request, 'reset_password.html', {'validlink': False})
    