from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView

from .forms import RegistroClienteForm, RegistroComercioForm


class RegistroClienteView(FormView):
    template_name = 'users/registro_cliente.html'
    form_class = RegistroClienteForm
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, 'Registro de cliente completado. Ya puedes iniciar sesión.')
        return super().form_valid(form)


class RegistroComercioView(FormView):
    template_name = 'users/registro_comercio.html'
    form_class = RegistroComercioForm
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, 'Registro de comercio enviado. Espera aprobación del administrador.')
        return super().form_valid(form)


class PerfilClienteView(LoginRequiredMixin, TemplateView):
    template_name = 'users/perfil_cliente.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_cliente:
            return redirect('core:home')
        return super().dispatch(request, *args, **kwargs)


class PerfilComercioView(LoginRequiredMixin, TemplateView):
    template_name = 'users/perfil_comercio.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_comercio:
            return redirect('core:home')
        return super().dispatch(request, *args, **kwargs)
