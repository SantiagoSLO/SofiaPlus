from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AuthenticationForm
from django.core.exceptions import ValidationError
from usuarios.models import Usuario, Perfil


class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        max_length=254,
        widget=forms.EmailInput(attrs={
            'autofocus': True,
            'class': 'form-control form-control-lg',
            'placeholder': 'Correo electrónico'
        })
    )
    password = forms.CharField(
        strip=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Contraseña'
        })
    )

    def clean_username(self):
        # Permitir login por email o username
        username = self.cleaned_data.get('username')
        try:
            Usuario.objects.get(email=username)
            return username
        except Usuario.DoesNotExist:
            return username


class RegistroCandidatoForm(forms.ModelForm):
    foto = forms.ImageField(
        required=False,
        widget=forms.FileInput(attrs={'class': 'form-control'}),
        help_text='JPG/PNG, máximo 2MB'
    )

    class Meta:
        model = Usuario
        fields = ['cedula', 'email', 'first_name', 'last_name', 'telefono', 'foto']
        widgets = {
            'cedula': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 12345678',
                'pattern': '\\d{8,12}'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombres'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Apellidos'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 3101234567',
                'pattern': '\\d{10,}'
            }),
        }

    def clean_cedula(self):
        cedula = self.cleaned_data['cedula']
        if Usuario.objects.filter(cedula=cedula).exists():
            raise ValidationError('Esta cédula ya está registrada.')
        return cedula

    def clean_email(self):
        email = self.cleaned_data['email']
        if Usuario.objects.filter(email=email).exists():
            raise ValidationError('Este correo ya está registrado.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        # La contraseña se genera automáticamente en la señal, aquí solo seteamos metadata
        user.username = self.cleaned_data['email']
        user.tipo_usuario = 'candidato'
        if commit:
            user.save()
        return user


class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['fecha_nacimiento', 'direccion', 'ciudad', 'pais', 'profesion',
                  'titulo_academico', 'experiencia', 'habilidades', 'biografia',
                  'linkedin', 'github', 'sitio_web']
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'direccion': forms.TextInput(attrs={'class': 'form-control'}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control'}),
            'pais': forms.TextInput(attrs={'class': 'form-control'}),
            'profesion': forms.TextInput(attrs={'class': 'form-control'}),
            'titulo_academico': forms.TextInput(attrs={'class': 'form-control'}),
            'experiencia': forms.NumberInput(attrs={'class': 'form-control'}),
            'habilidades': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Separadas por comas'
            }),
            'biografia': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),
            'linkedin': forms.URLInput(attrs={'class': 'form-control'}),
            'github': forms.URLInput(attrs={'class': 'form-control'}),
            'sitio_web': forms.URLInput(attrs={'class': 'form-control'}),
        }


class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['email', 'first_name', 'last_name', 'foto', 'telefono']
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'foto': forms.FileInput(attrs={'class': 'form-control'}),
        }


class CambiarPasswordForm(forms.Form):
    """Formulario para cambiar la contraseña"""
    password_actual = forms.CharField(
        label='Contraseña Actual',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese su contraseña actual'
        })
    )
    password_nueva = forms.CharField(
        label='Nueva Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese la nueva contraseña'
        }),
        min_length=8,
        help_text='Mínimo 8 caracteres'
    )
    password_confirmar = forms.CharField(
        label='Confirmar Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirme la nueva contraseña'
        })
    )
    
    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)
    
    def clean_password_actual(self):
        password_actual = self.cleaned_data.get('password_actual')
        if not self.user.check_password(password_actual):
            raise ValidationError('La contraseña actual es incorrecta.')
        return password_actual
    
    def clean_password_confirmar(self):
        password_nueva = self.cleaned_data.get('password_nueva')
        password_confirmar = self.cleaned_data.get('password_confirmar')
        if password_nueva and password_confirmar and password_nueva != password_confirmar:
            raise ValidationError('Las contraseñas no coinciden.')
        return password_confirmar
    
    def save(self):
        password_nueva = self.cleaned_data.get('password_nueva')
        self.user.set_password(password_nueva)
        self.user.save()
        return self.user
