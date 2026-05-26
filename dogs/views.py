from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Dog
from .serializers import DogSerializer
from django.shortcuts import render


def inicio(request):
    return render(request, 'dogs/index.html')


@api_view(['GET'])
def obtener_perros(request):
    perros = Dog.objects.all()
    serializer = DogSerializer(perros, many=True)

    if not perros.exists():
        return Response({
            "mensaje": "No hay perros registrados",
            "total": 0,
            "data": []
        })

    return Response({
        "mensaje": "Perros obtenidos correctamente",
        "total": perros.count(),
        "data": serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def obtener_perro_por_id(request, id):
    try:
        perro = Dog.objects.get(id=id)

    except Dog.DoesNotExist:
        return Response(
            {
                "mensaje": "Perro no encontrado"
            },
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = DogSerializer(perro)

    return Response({
        "mensaje": "Perro encontrado correctamente",
        "data": serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def obtener_por_raza(request, raza):
    perros = Dog.objects.filter(raza__icontains=raza)

    if not perros.exists():
        return Response({
            "mensaje": "No se encontraron perros de esa raza",
            "data": []
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = DogSerializer(perros, many=True)

    return Response({
        "mensaje": "Perros filtrados por raza",
        "total": perros.count(),
        "data": serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def buscar_perros(request, nombre):
    perros = Dog.objects.filter(nombre__icontains=nombre)

    if not perros.exists():
        return Response({
            "mensaje": "No se encontraron coincidencias",
            "data": []
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = DogSerializer(perros, many=True)

    return Response({
        "mensaje": "Resultados de búsqueda",
        "total": perros.count(),
        "data": serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def filtrar_perros(request):

    perros = Dog.objects.all()

    edad_min = request.GET.get('edad_min')
    edad_max = request.GET.get('edad_max')
    vacunado = request.GET.get('vacunado')
    tamano = request.GET.get('tamano')
    adoptado = request.GET.get('adoptado')
    ordenar = request.GET.get('ordenar')

    try:

        if edad_min:
            edad_min = int(edad_min)
            perros = perros.filter(edad__gte=edad_min)

        if edad_max:
            edad_max = int(edad_max)
            perros = perros.filter(edad__lte=edad_max)

    except ValueError:
        return Response({
            "mensaje": "Los parámetros de edad deben ser números"
        }, status=status.HTTP_400_BAD_REQUEST)

    if vacunado is not None:

        if vacunado.lower() not in ['true', 'false']:
            return Response({
                "mensaje": "El parámetro vacunado debe ser true o false"
            }, status=status.HTTP_400_BAD_REQUEST)

        perros = perros.filter(
            vacunado=vacunado.lower() == 'true'
        )

    if tamano:
        perros = perros.filter(tamano__iexact=tamano)

    if adoptado is not None:

        if adoptado.lower() not in ['true', 'false']:
            return Response({
                "mensaje": "El parámetro adoptado debe ser true o false"
            }, status=status.HTTP_400_BAD_REQUEST)

        perros = perros.filter(
            adoptado=adoptado.lower() == 'true'
        )

    if ordenar:

        campos_validos = [
            'edad',
            '-edad',
            'peso',
            '-peso',
            'nombre',
            '-nombre'
        ]

        if ordenar not in campos_validos:
            return Response({
                "mensaje": "Campo de ordenamiento inválido"
            }, status=status.HTTP_400_BAD_REQUEST)

        perros = perros.order_by(ordenar)

    serializer = DogSerializer(perros, many=True)

    if not perros.exists():
        return Response({
            "mensaje": "No se encontraron perros con esos filtros",
            "total": 0,
            "data": []
        }, status=status.HTTP_404_NOT_FOUND)

    return Response({
        "mensaje": "Resultados filtrados",
        "total": perros.count(),
        "data": serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def perros_adoptables(request):

    perros = Dog.objects.filter(
        adoptado=False,
        vacunado=True
    )

    if not perros.exists():
        return Response({
            "mensaje": "No hay perros disponibles para adopción",
            "data": []
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = DogSerializer(perros, many=True)

    return Response({
        "mensaje": "Perros disponibles para adopción",
        "total": perros.count(),
        "data": serializer.data
    }, status=status.HTTP_200_OK)