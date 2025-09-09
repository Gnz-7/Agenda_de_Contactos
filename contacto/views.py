from django.shortcuts import render, redirect
from .form import ContactoForm
from .models import Contacto


def index(request):
    
    
    contacto = Contacto.objects.filter(nombre__contains=request.GET.get('search',"")) # Importante recordar esto para la busqueda exacta de datos
    
    
    
    
    return render(request, 'contacto/contacto.html', {'contactos' : contacto})

# -------------------------------------------------------------------------------------------------------------

def añadir(request):
    
    if request.method == 'POST':
        dato = ContactoForm(request.POST)
        
        if dato.is_valid():
            dato.save()
            return redirect('añadir')
            
    else:
        dato = ContactoForm()
    
    return render(request, 'contacto/añadir.html', {'datos': dato})

# -------------------------------------------------------------------------------------------------------------


def ver(request, id):
    
    ver = Contacto.objects.get(id=id)
    
    return render(request, 'contacto/ver.html',{'vista': ver, 'nombre': ver.nombre})

# -------------------------------------------------------------------------------------------------------------

def editar(request, id):
    
    contacto = Contacto.objects.get(id=id)
    
    if request.method == 'POST':
        form = ContactoForm(request.POST, instance=contacto)
        
        if form.is_valid():
            form.save()
            return redirect('editar')  
            
    else:
        form = ContactoForm(instance=contacto)

        return render(request, 'contacto/editar.html', {'formulario': form, 'nombre': contacto.nombre})
    
# -------------------------------------------------------------------------------------------------------------
    
def borrar(request, id):
    contact = Contacto.objects.get(id=id)

    if request.method == 'POST':
        if 'confirmar' in request.POST:
            contact.delete()
        return redirect('contacto')
    
    return render(request, 'contacto/borrar.html', {'contact': contact, 'nombre': contact.nombre})
