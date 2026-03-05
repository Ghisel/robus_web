from django.shortcuts import render

def inicio(request): #request peticion del navegador*
    return render(request, 'web/inicio.html') #render devuelve un archivo html 'web/inicio...template'

def nosotros(request):
    return render(request, 'web/nosotros.html')

def novedades(request):
    return render(request, 'web/novedades.html')

def servicios(request):
    return render(request, 'web/servicios.html')

def contacto(request):
    return render(request, 'web/contacto.html')

