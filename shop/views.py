from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import TemplateView
from .models import Producto, Oferta


class ComercioRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    login_url = 'users:login'

    def test_func(self):
        return self.request.user.is_comercio and hasattr(self.request.user, 'comercio')


class DashboardComercioView(ComercioRequiredMixin, TemplateView):
    template_name = 'shop/dashboard_comercio.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        comercio = self.request.user.comercio
        productos = comercio.productos.all()
        ofertas_activas = Oferta.objects.filter(producto__comercio=comercio, is_active=True)
        context['comercio'] = comercio
        context['productos'] = productos
        context['ofertas_activas'] = ofertas_activas
        context['estadisticas'] = {
            'total_productos': productos.count(),
            'total_ofertas': ofertas_activas.count(),
            'total_categorias': productos.values('categoria').distinct().count(),
        }
        return context
