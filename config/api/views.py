from .models import Building, Comment, ConstructionCompany
from .serializers import CommetnSerializer, ConstructionCompanySerializer, BuildingSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import get_object_or_404

class ConstuctionCompanyAPIViewSet(ModelViewSet):
    queryset = ConstructionCompany.objects.all()
    serializer_class = ConstructionCompanySerializer

class BuildingAPIViewSet(ModelViewSet):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer

class CommentAPIViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommetnSerializer

    def perform_create(self, serializer):
        building = get_object_or_404(Building, id=self.kwargs.get('building_id'))
        serializer.validated_data['building'] = building
        serializer.validated_data['user'] = self.request.user
        serializer.save()
        return serializer   