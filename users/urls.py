from django.urls import path
from django.contrib.auth.views import LogoutView, LoginView

from .forms import LoginForm
from .views import (
    RegistroClienteView,
    RegistroComercioView,
    PerfilClienteView,
    PerfilComercioView,
)

app_name = 'users'

urlpatterns = [
    path('registro/cliente/', RegistroClienteView.as_view(), name='registro_cliente'),
    path('registro/comercio/', RegistroComercioView.as_view(), name='registro_comercio'),
    path('login/', LoginView.as_view(template_name='users/login.html', authentication_form=LoginForm), name='login'),
    path('logout/', LogoutView.as_view(next_page='core:home'), name='logout'),
    path('perfil/cliente/', PerfilClienteView.as_view(), name='perfil_cliente'),
    path('perfil/comercio/', PerfilComercioView.as_view(), name='perfil_comercio'),
]
