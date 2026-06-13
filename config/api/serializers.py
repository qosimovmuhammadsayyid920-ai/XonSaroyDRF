from .models import Building, ConstructionCompany, Comment
from rest_framework import serializers

class  ConstructionCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstructionCompany
        fields = "__all__"

class BuildingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Building
        fields = "__all__"

class CommetnSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'message', 'created_at', 'building', 'user']
        read_only_fields = ['user', 'building']