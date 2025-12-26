from rest_framework import viewsets, filters
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    
    filter_backends = [filters.OrderingFilter]
    
    ordering_fields = ['created_at', 'id'] 
    
    ordering = ['-created_at']