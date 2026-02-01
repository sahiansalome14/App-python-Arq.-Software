from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UsuarioForm

def agregar_persona(request):
    if request.method == "POST":
        form = UsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            messages.success(
                request,
                f"'{usuario.nombre}' registrado exitosamente."
            )
            return redirect('agregar_persona')
    else:
        form = UsuarioForm()

    return render(request, 'usuarios/formulario.html', {
        'form': form
    })
