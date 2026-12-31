from django.db.models import Q
from rest_framework import permissions, viewsets
from .models import Project, Task
from .serializers import ProjectSerializer, TaskSerializer

def visible_projects(user):
    return Project.objects.filter(Q(owner=user) | Q(members=user)).distinct()

class OwnerCanEdit(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.method in permissions.SAFE_METHODS or obj.owner == request.user

class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated, OwnerCanEdit]

    def get_queryset(self):
        return visible_projects(self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer

    def get_queryset(self):
        return Task.objects.filter(project__in=visible_projects(self.request.user))