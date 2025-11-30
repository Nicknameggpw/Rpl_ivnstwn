from django.contrib import admin
from django.urls import path, include
from mahasiswa import views
from django.views.generic import RedirectView

urlpatterns = [
path('admin/', admin.site.urls),
path('mahasiswa/', include('mahasiswa.urls')),
path('accounts/', include('accounts.urls')),
path('', views.home, name='home'),
path('', RedirectView.as_view(url='/mahasiswa/')),
]