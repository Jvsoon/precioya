from django.urls import path
from .views import DashboardComercioView

app_name = 'shop'

urlpatterns = [
    path('dashboard/', DashboardComercioView.as_view(), name='dashboard'),
]
