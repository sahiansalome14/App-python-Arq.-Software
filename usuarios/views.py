from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Usuario

def agregar_persona(request):
    nombre_ingresado = ''

    if request.method == "POST":
        # Limpiar y normalizar
        nombre_ingresado = request.POST.get('nombre', '').strip()

        # Validaciones
        if not nombre_ingresado:
            messages.error(request, "El nombre no puede estar vacío.")
        elif len(nombre_ingresado) > 100:
            messages.error(request, "El nombre es demasiado largo (máx. 100 caracteres).")
        else:
            # Capitalizar nombre
            nombre_ingresado = nombre_ingresado.title()

            # Guardar en la base de datos
            Usuario.objects.create(nombre=nombre_ingresado)
            messages.success(request, f"'{nombre_ingresado}' registrado exitosamente.")
            
            # Limpiar el formulario con redirect para evitar reenvío
            return redirect('agregar_persona')

    # Obtener todas las personas registradas
    personas = Usuario.objects.all()

    return render(request, 'usuarios/formulario.html', {
        'personas': personas,
        'nombre_ingresado': nombre_ingresado
    })
