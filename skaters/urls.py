from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SkaterViewSet, TrucoViewSet

router = DefaultRouter()
router.register(r'skaters', SkaterViewSet)
router.register(r'trucos', TrucoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
