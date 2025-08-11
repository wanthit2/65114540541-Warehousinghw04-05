from django.urls import path
from .views import ontime_list

urlpatterns = [
    path('', ontime_list, name='flight.html'),
]