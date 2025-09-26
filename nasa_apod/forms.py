from django import forms
from datetime import date, datetime

class FormularioFecha(forms.Form):
    # Formulario simple que permite ingresar fecha en calendario o manual. 
    fecha = forms.DateField(
        label= "Fecha",
        required=True,
        input_formats=["%d-%m-%Y", "%Y-%m-%d"],
        widget=forms.DateInput(
            format="%Y-%m-%d", 
            attrs={
                "type": "date",
                "min": "1995-06-16",                    # fecha inicio APOD
                "placeholder": "dd-mm-aaaa",
                "id": "campo-fecha",
            }
        )
    )

    def clean_fecha(self):
        # Valida que la fecha se encuentre entre el min y hoy.
        valor = self.cleaned_data.get("fecha")

        if not valor: 
            raise forms.ValidationError("Por favor ingresa una fecha")
    
        fecha_minima = date(1995, 6, 16)
        fecha_maxima = date.today()

        if valor < fecha_minima:
            raise forms.ValidationError("APOD existe desde el 16-06-1995. Elige otra fecha.")
        
        if valor > fecha_maxima:
            raise forms.ValidationError("La fecha no puede ser futura. Elige otra fecha.")
        
        return valor