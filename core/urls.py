from django.urls import path
from .views import HomeView, ExplorarView, OfertasView

app_name = 'core'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('explorar/', ExplorarView.as_view(), name='explorar'),
    path('ofertas/', OfertasView.as_view(), name='ofertas'),
]
