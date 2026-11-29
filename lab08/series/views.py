from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Serie
from .serializers import SerieSerializer

class IndexView(APIView):
    def get(self, request):
        return Response({'mensaje': 'servidor activo'})

class SeriesView(APIView):
    def get(self, request):
        series = Serie.objects.all()
        serializer = SerieSerializer(series, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SerieSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

class SerieDetailView(APIView):
    def get(self, request, serie_id):
        serie = get_object_or_404(Serie, pk=serie_id)
        serializer = SerieSerializer(serie)
        return Response(serializer.data)

    def put(self, request, serie_id):
        serie = get_object_or_404(Serie, pk=serie_id)
        serializer = SerieSerializer(serie, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, serie_id):
        serie = get_object_or_404(Serie, pk=serie_id)
        data = SerieSerializer(serie).data
        serie.delete()
        return Response(data)
