from django.views.generic import TemplateView
from shop.models import Producto


class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['destacados'] = Producto.objects.filter(oferta__is_active=True)[:6]
        return context


class ExplorarView(TemplateView):
    template_name = 'core/explorar.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['productos'] = Producto.objects.select_related('comercio', 'categoria').all()[:24]
        return context


class OfertasView(TemplateView):
    template_name = 'core/ofertas.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['ofertas'] = Producto.objects.filter(oferta__is_active=True).select_related('comercio', 'categoria')
        return context
