from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.contrib import messages


def admin_or_owner_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.is_admin or request.user.role_owner:
            return view_func(request, *args, **kwargs)
        messages.error(request, "Only Admin or Owner can access this page.")
        return redirect('login')
    return wrapper

def admin_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.is_admin :
            return view_func(request, *args, **kwargs)
        messages.error(request, "Only Admin  can access this page.")
        return redirect('login')
    return wrapper

def owner_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.role_owner:
            return view_func(request, *args, **kwargs)
        messages.error(request, "Only Owner can access this page.")
        return redirect('login')
    return wrapper


def tenant_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.role_owner and not request.user.is_admin:
            return view_func(request, *args, **kwargs)
        messages.error(request, "Only Tenant can access this page.")
        return redirect('login')
    return wrapper