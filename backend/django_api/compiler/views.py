#from django.shortcuts import render

from rest_framework import viewsets
from .models import CodeSnippet
from .serializers import CodeSnippetSerializer 
from rest_framework.permissions import IsAuthenticated 


# Create your views here.

class CodeSnippetSerializer(viewsets.ModelViewSet):
    serializer_class = CodeSnippetSerializer
    queryset = CodeSnippet.objects.all()
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(user = self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user= self.request.user)


