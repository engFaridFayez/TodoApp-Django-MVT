from core import views
from django.contrib import admin
from django.urls import include, path

from todoapp import settings

urlpatterns = [
    path('',views.home,name='home'),
    path('admin/', admin.site.urls),
    path('core/', include('core.urls')),
    path('users/', include('users.urls')),

]
if settings.DEBUG:
    # Include django_browser_reload URLs only in DEBUG mode
    urlpatterns += [
        path("__reload__/", include("django_browser_reload.urls")),
    ]