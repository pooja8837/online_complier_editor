from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CodeSnippetViewSet

router = DefaultRouter()
router.register(r'codes', CodeSnippetViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
