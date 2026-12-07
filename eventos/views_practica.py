from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect

def indice(request):
    return HttpResponse("Laboratorio de rutas: prueba /practica/hola/Ana/")

def hola(request, nombre):
    return HttpResponse(f"Hola, {nombre}. Bienvenido a la agenda.")


def doble(request, numero):
    return HttpResponse(f"El doble de {numero} es {numero * 2}.")
#ejercicio crear una vista que compruebe si un numero es par oh impar
def par_o_impar(request, numero):
    if numero%2 ==0:
        return HttpResponse(f"El numero {numero} es Par")
    else:
        return HttpResponse(f"El numero {numero} es Impar")
        