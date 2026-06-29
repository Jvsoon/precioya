from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError

from .models import User, Comercio, validar_rut_chileno

VALID_DOMINIOS = ['gmail.com', 'hotmail.com', 'outlook.com', 'msn.com', 'yahoo.com', 'empresa.cl']


class RegistroClienteForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'rut', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data['email']
        dominio = email.split('@')[-1].lower()
        if dominio not in VALID_DOMINIOS:
            raise ValidationError('El dominio de correo no es válido.')
        return email

    def clean_rut(self):
        rut = self.cleaned_data['rut']
        validar_rut_chileno(rut)
        return rut

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_cliente = True
        if commit:
            user.save()
        return user


class RegistroComercioForm(UserCreationForm):
    nombre_comercio = forms.CharField(max_length=120)
    descripcion = forms.CharField(widget=forms.Textarea, required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'rut', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data['email']
        dominio = email.split('@')[-1].lower()
        if dominio not in VALID_DOMINIOS:
            raise ValidationError('El dominio de correo no es válido.')
        return email

    def clean_rut(self):
        rut = self.cleaned_data['rut']
        validar_rut_chileno(rut)
        return rut

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_comercio = True
        user.is_active = False
        if commit:
            user.save()
            Comercio.objects.create(
                user=user,
                nombre=self.cleaned_data['nombre_comercio'],
                descripcion=self.cleaned_data['descripcion'],
            )
        return user


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Usuario')
    password = forms.CharField(label='Contraseña', widget=forms.PasswordInput)
