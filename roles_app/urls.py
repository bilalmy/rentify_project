from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
   path('owner_dashboard/',views.owner_dashboard,name='owner_dashboard'),
      path('tenant_dashboard/',views.tenant_dashboard,name='tenant_dashboard'),
          path('profile/',views.profile,name='profile'),
          path('tenant_properties/',views.tenant_properties,name='tenant_properties')
]


#enable to serve image
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)