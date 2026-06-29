from django.db import models
from django.utils import timezone
from users.models import Comercio


class Categoria(models.Model):
    nombre = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name = 'categoría'
        verbose_name_plural = 'categorías'

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    comercio = models.ForeignKey(Comercio, on_delete=models.CASCADE, related_name='productos')
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, related_name='productos')
    nombre = models.CharField(max_length=180)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=0)
    imagen_url = models.URLField(blank=True)
    disponible = models.BooleanField(default=True)
    creado_el = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creado_el']

    def __str__(self):
        return self.nombre

    def precio_actual(self):
        if hasattr(self, 'oferta') and self.oferta.is_active:
            return self.oferta.precio_oferta
        return self.precio


class Oferta(models.Model):
    producto = models.OneToOneField(Producto, on_delete=models.CASCADE, related_name='oferta')
    porcentaje = models.PositiveSmallIntegerField(default=10)
    precio_oferta = models.DecimalField(max_digits=10, decimal_places=0)
    inicio = models.DateTimeField(default=timezone.now)
    fin = models.DateTimeField()
    is_active = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'oferta'
        verbose_name_plural = 'ofertas'

    def __str__(self):
        return f'{self.producto.nombre} - {self.porcentaje}%'

    def save(self, *args, **kwargs):
        if not self.precio_oferta:
            self.precio_oferta = self.producto.precio * (100 - self.porcentaje) / 100
        ahora = timezone.now()
        self.is_active = self.inicio <= ahora <= self.fin
        super().save(*args, **kwargs)
