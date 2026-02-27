from django import forms
from django import forms
from django.core.exceptions import ValidationError
from evaluaciones.models import Categoria, Pregunta, OpcionRespuesta, Examen, Respuesta


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion', 'icono', 'color', 'activa']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'icono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: fas fa-book'
            }),
            'color': forms.TextInput(attrs={
                'class': 'form-control',
                'type': 'color'
            }),
            'activa': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class OpcionRespuestaFormSet(forms.BaseInlineFormSet):
    def clean(self):
        super().clean()
        correctas = 0
        for form in self.forms:
            if form.cleaned_data.get('DELETE'):
                continue
            if form.cleaned_data.get('es_correcta'):
                correctas += 1
        
        if correctas != 1:
            raise ValidationError('Debe haber exactamente una respuesta correcta.')


class PreguntaForm(forms.ModelForm):
    class Meta:
        model = Pregunta
        fields = ['categoria', 'texto', 'explicacion', 'dificultad', 'puntos', 'activa']
        widgets = {
            'categoria': forms.Select(attrs={'class': 'form-control'}),
            'texto': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Ingrese la pregunta (20-500 caracteres)'
            }),
            'explicacion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Explicación o retroalimentación'
            }),
            'dificultad': forms.Select(attrs={'class': 'form-control'}),
            'puntos': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1'
            }),
            'activa': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_texto(self):
        texto = self.cleaned_data['texto']
        if len(texto) < 20:
            raise ValidationError('La pregunta debe tener al menos 20 caracteres.')
        if len(texto) > 500:
            raise ValidationError('La pregunta no puede exceder 500 caracteres.')
        return texto


class OpcionRespuestaForm(forms.ModelForm):
    class Meta:
        model = OpcionRespuesta
        fields = ['texto', 'es_correcta', 'orden']
        widgets = {
            'texto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Opción de respuesta'
            }),
            'es_correcta': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'orden': forms.NumberInput(attrs={
                'class': 'form-control',
                'type': 'hidden'
            }),
        }

    def clean_texto(self):
        texto = self.cleaned_data['texto']
        if len(texto) < 1:
            raise ValidationError('La opción no puede estar vacía.')
        if len(texto) > 200:
            raise ValidationError('La opción no puede exceder 200 caracteres.')
        return texto


class ExamenForm(forms.ModelForm):
    class Meta:
        model = Examen
        fields = ['candidato', 'tiempo_limite', 'puntaje_total']
        widgets = {
            'candidato': forms.Select(attrs={'class': 'form-control'}),
            'tiempo_limite': forms.NumberInput(attrs={
                'class': 'form-control',
                'help_text': 'Segundos (3600 = 60 minutos)'
            }),
            'puntaje_total': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class RespuestaForm(forms.ModelForm):
    class Meta:
        model = Respuesta
        fields = ['opcion_seleccionada']
        widgets = {
            'opcion_seleccionada': forms.RadioSelect(),
        }

class EmailForm(forms.Form):
    destinatario = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    asunto = forms.CharField(max_length=255, widget=forms.TextInput(attrs={'class': 'form-control'}))
    mensaje = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 6}))
    archivo = forms.FileField(required=False, widget=forms.ClearableFileInput(attrs={'class': 'form-control'}))
