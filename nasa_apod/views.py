from django.shortcuts import render
from datetime import date
from .forms import FormularioFecha  
from .services import obtener_apod

def seleccionar_fecha(request):
    # vista que muestra el formulario y consulta la API de NASA
    fecha_confirmada = None
    apod = None

    if request.method == "POST":
        form = FormularioFecha(request.POST)
        if form.is_valid():
            fecha = form.cleaned_data["fecha"]              #Fecha validada del formulario
            fecha_confirmada = fecha.strftime("%d-%m-%Y")   #Se convierte a formato dd-mm-aaaa para mostrar 
            apod = obtener_apod(fecha)                      #Se piden los datos a la NASA
    else: 
        #Al abrir la página se muestra el formulario con la fecha de hoy
        form = FormularioFecha(initial={"fecha": date.today().strftime("%Y-%m-%d")})
    
    #Pasamos los datos al template
    return render(request, "nasa_apod/seleccionar_fecha.html", {
        "form": form,
        "fecha_confirmada": fecha_confirmada,
        "apod": apod,
    })
