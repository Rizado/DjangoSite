from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/settings/', include('settings.urls')),
    path('admin/', admin.site.urls),
    path('', include('user.urls', namespace='user')),
]
