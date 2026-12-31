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

from .models import Issue, Comment
from .serializers import IssueSerializer, CommentSerializer

class AuthorCanEdit(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.method in permissions.SAFE_METHODS or obj.author == request.user

class IssueViewSet(viewsets.ModelViewSet):
    serializer_class = IssueSerializer

    def get_queryset(self):
        return Issue.objects.filter(project__in=visible_projects(self.request.user))

    def perform_create(self, serializer):
        serializer.save(reporter=self.request.user)

class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated, AuthorCanEdit]

    def get_queryset(self):
        return Comment.objects.filter(
            issue__project__in=visible_projects(self.request.user))

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)