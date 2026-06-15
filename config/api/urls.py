from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import CommentAPIViewSet, BuildingAPIViewSet, ConstuctionCompanyAPIViewSet, ManagerAPIViewSet

router = SimpleRouter()
router.register('buildings', BuildingAPIViewSet)
router.register('constructions', ConstuctionCompanyAPIViewSet)
router.register('managers', ManagerAPIViewSet)

urlpatterns = [
    path('', include(router.urls)),

    path('buildings/<int:building_id>/comments/',
         CommentAPIViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='movie-list'),

    path('buildings/<int:building_id>/comments/<int:pk>/',
         CommentAPIViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
         name='movie-detail'),
]