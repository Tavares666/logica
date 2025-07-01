from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name='raizes_app'

urlpatterns = [
    path('', views.index, name='index'),
    path('calcula/', views.calcula_raizes, name='princ'),
    path('home/', views.home, name='home'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)