from .models import Building, ConstructionCompany, Comment, Manager
from rest_framework import serializers

class ManagerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manager
        fields = '__all__'

class ConstructionCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstructionCompany
        fields = ['id', 'name', 'phone', 'logo',]

class BuildingSerializer(serializers.ModelSerializer):
    company = serializers.CharField(source='company.name')
    manager = serializers.CharField(source='manager.name')
    class Meta:
        model = Building
        fields = ['id', 'name', 'address', 'company', 'manager']
        

class CommetnSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'message', 'created_at', 'building', 'user']
        read_only_fields = ['user', 'building']

class BuildingSerializerForConstruction(serializers.ModelSerializer):
    class Meta:
        model = Building
        fields = ['id', 'name', 'description', 'address']

class ConstructionCompanySerializerForDetail(serializers.ModelSerializer):
    buildings = BuildingSerializerForConstruction(many=True, read_only=True)
    class Meta:
        model = ConstructionCompany
        fields = ['id', 'name', 'description', 'phone', 'logo', 'created_at', 'buildings']
