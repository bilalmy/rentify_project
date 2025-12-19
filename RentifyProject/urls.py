from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('accounts_app.urls')),
     path('',include('payment_app.urls')),
     path('',include('roles_app.urls')),
     path('',include('property_app.urls')),
     path('',include('admin_panel_app.urls'))
]
