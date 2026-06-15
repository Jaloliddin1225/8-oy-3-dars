from rest_framework import serializers
from .models import ConstructionCompany,Building

class CompanySerializer(serializers.Serializer):
    id = serializers.BigIntegerField(read_only=True)
    name = serializers.CharField(max_length=255)

    def create(self, validated_data):
        company = ConstructionCompany.objects.create(**validated_data)
        return company

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.save()
        return instance


class BuildingSerializer(serializers.Serializer):
    id = serializers.BigIntegerField(read_only=True)
    name = serializers.CharField(max_length=255)
    title = serializers.CharField(required=False)
    floors = serializers.IntegerField()
    created = serializers.DateTimeField(read_only=True)
    company_id = serializers.IntegerField()

    def create(self, validated_data):
        building = Building.objects.create(**validated_data)
        return building

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name',instance.name)
        instance.title = validated_data.get('title',instance.title)
        instance.floors = validated_data.get('floors',instance.floors)
        instance.company_id = validated_data.get('company_id',instance.company_id)
        instance.save()
        return instance