from .models import Building, Comment, ConstructionCompany, Manager
from .serializers import CommetnSerializer, ConstructionCompanySerializer, BuildingSerializer, ConstructionCompanySerializerForDetail, ManagerSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import get_object_or_404


class ConstuctionCompanyAPIViewSet(ModelViewSet):
    queryset = ConstructionCompany.objects.all().defer('description', 'created_at').prefetch_related('buildings')

    def get_serializer_class(self):
        if self.kwargs.get('pk'):
            return ConstructionCompanySerializerForDetail
        return ConstructionCompanySerializer

class BuildingAPIViewSet(ModelViewSet):
    queryset = Building.objects.all().only('id', 'name', 'address', 'company', 'manager').select_related('company', 'manager',)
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


class ManagerAPIViewSet(ModelViewSet):
    queryset = Manager.objects.all()
    serializer_class = ManagerSerializer
