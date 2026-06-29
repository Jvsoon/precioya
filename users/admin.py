from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import User, Comercio


@admin.action(description='Aprobar comercios seleccionados')
def aprobar_comercios(modeladmin, request, queryset):
    queryset.update(is_active=True)


@admin.action(description='Suspender comercios seleccionados')
def suspender_comercios(modeladmin, request, queryset):
    queryset.update(is_active=False)


class ComercioInline(admin.StackedInline):
    model = Comercio
    extra = 0
    readonly_fields = ('aprobado',)


class UserAdmin(DjangoUserAdmin):
    model = User
    list_display = ('username', 'email', 'is_active', 'is_comercio', 'is_cliente')
    list_filter = ('is_comercio', 'is_cliente', 'is_active')
    search_fields = ('username', 'email', 'rut')
    ordering = ('username',)
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Permisos', {'fields': ('is_active', 'is_comercio', 'is_cliente', 'is_staff', 'is_superuser')}),
        ('Información adicional', {'fields': ('rut',)}),
    )
    inlines = [ComercioInline]


@admin.register(Comercio)
class ComercioAdmin(admin.ModelAdmin):
    list_display = ('user', 'nombre', 'aprobado', 'activo')
    list_filter = ('aprobado', 'activo')
    search_fields = ('nombre', 'user__username', 'user__email')
    actions = [aprobar_comercios, suspender_comercios]
