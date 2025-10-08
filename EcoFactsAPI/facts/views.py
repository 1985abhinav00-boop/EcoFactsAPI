from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Fact
from .serializers import FactSerializer

@api_view(['GET'])
def api_overview(request):
    routes = {
        '/facts/': 'List all facts',
        '/facts/<id>/': 'Get a specific fact',
    }
    return Response(routes)

@api_view(['GET'])
def get_facts(request):
    facts = Fact.objects.all()
    serializer = FactSerializer(facts, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_fact(request, pk):
    try:
        fact = Fact.objects.get(id=pk)
        serializer = FactSerializer(fact)
        return Response(serializer.data)
    except Fact.DoesNotExist:
        return Response({'error': 'Fact not found'}, status=404)
