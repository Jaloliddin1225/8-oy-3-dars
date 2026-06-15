from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import ConstructionCompany, Building
from rest_framework.request import Request
from .serializers import CompanySerializer,BuildingSerializer
from rest_framework.generics import get_object_or_404

class CompanyApiView(APIView):
    def get(self, request, pk: int = None):


        if not pk:
            return Response(CompanySerializer(ConstructionCompany.objects.all(),many=True).data)
        else:
            return Response(CompanySerializer(ConstructionCompany.objects.get(pk=pk)).data)

    def post(self, request: Request, pk: int = None):

        if not pk:
           serializer = CompanySerializer(data=request.data)
           serializer.is_valid(raise_exception=True)
           company = serializer.save()
           return Response(CompanySerializer(company).data)
        else:
            return Response({'message': 'Method POST not allowed'}, status=405)

    def put(self,request:Request,pk:int = None):
        if not pk:
            return Response({"message":"Method post not allowed"},status=405)
        else:
            company = get_object_or_404(ConstructionCompany,pk = pk)
            serializer = CompanySerializer(data=request.data,instance=company)
            serializer.is_valid(raise_exception=True)
            serializer.save()



            return Response(CompanySerializer(company).data)

    def delete(self,request:Request,pk:int = None):
        company =get_object_or_404(ConstructionCompany,pk = pk)
        company.delete()
        return Response({
            'message':'Company deleted successful'
        },
            status=204
        )


class BuildingApiView(APIView):
    def get(self, request, pk: int = None):


        if not pk:
            return Response( BuildingSerializer( Building.objects.all(),many=True).data)
        else:
            return Response(BuildingSerializer(Building.objects.get(pk = pk)).data)

    def post(self,request:Request,pk:int = None):
        if not pk:
            serializer = BuildingSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            building = serializer.save()
            return Response(BuildingSerializer(building).data)
        else:
            return Response({'message':'Method POST not allowed'},status=405)

    def put(self,request:Request,pk:int = None):
        if not pk:
            return Response({'message': 'Method POST not allowed'}, status=405)
        else:
            building = get_object_or_404(Building,pk = pk)
            serializer = BuildingSerializer(data=request.data,instance=building)
            serializer.is_valid(raise_exception=True)
            serializer.save()

            return Response(BuildingSerializer(building).data)

    def delete(self,request:Request,pk:int = None):
        building = get_object_or_404(Building,pk = pk)
        building.delete()
        return Response({
            'message': 'Building deleted successful'
        },
            status=204
        )



