from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    #Auth
    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    #users
    path('users/',views.users,name='users'),
    path('deleteUser/<int:id>',views.deleteUser,name='deleteUser'),
    path('editUser/<int:id>',views.editUser,name='editUser'),

    #propeties
     path('all_properties/',views.all_properties,name='all_properties'),

    #payment
     path('all_payments/',views.all_payments,name='all_payments'),

]
