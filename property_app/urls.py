from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
   #Property
  path('add_property/',views.add_property,name='add_property'),
  path('delete_property/<int:id>/', views.delete_property, name='delete_property'),
  path('edit_property/<int:id>/', views.edit_property, name='edit_property'),
  path('property_details/<int:id>',views.property_details,name='property_details'),

  #Applications (tenant)
 path('apply_property/<int:id>/', views.apply_property, name='apply_property'),
path('tenant_applications/', views.tenant_applications, name='tenant_applications'),

  #Applications (owner)
 path('owner_applications/', views.owner_applications, name='owner_applications'),
  path('approve_application/<int:id>/', views.approve_application, name='approve_application'),
  path('reject_application/<int:id>/', views.reject_application, name='reject_application'),
]