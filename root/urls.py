from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from main.views import texnika_list, texnika_detail, register_view, login_view, logout_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', texnika_list, name='texnika_list'),
    path('texnika/<slug:slug>/', texnika_detail, name='texnika_detail'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)