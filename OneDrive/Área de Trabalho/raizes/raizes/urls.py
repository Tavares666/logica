
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('', include('raizes_app.urls')),
    path('admin/', admin.site.urls),
]

