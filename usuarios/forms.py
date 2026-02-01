from django import forms
from .models import Usuario

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa tu nombre'
            })
        }


    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre', '').strip()

        if not nombre:
            raise forms.ValidationError("El nombre no puede estar vacío.")

        if len(nombre) > 100:
            raise forms.ValidationError(
                "El nombre es demasiado largo (máximo 100 caracteres)."
            )

        return nombre.title()


