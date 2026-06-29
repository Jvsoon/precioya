from django.contrib.auth.decorators import user_passes_test
from django.urls import reverse_lazy


def solo_cliente(function=None):
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and u.is_cliente,
        login_url=reverse_lazy('users:login')
    )
    if function:
        return actual_decorator(function)
    return actual_decorator


def solo_comercio(function=None):
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and u.is_comercio,
        login_url=reverse_lazy('users:login')
    )
    if function:
        return actual_decorator(function)
    return actual_decorator


def solo_admin(function=None):
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and u.is_staff,
        login_url=reverse_lazy('users:login')
    )
    if function:
        return actual_decorator(function)
    return actual_decorator
