from django.db.models import Q
from rest_framework import viewsets
from .models import Project, Task, Issue, Comment
from .permissions import ProjectPermission, DeleteByLead, AuthorCanEdit, is_admin
from .serializers import (ProjectSerializer, TaskSerializer,
                          IssueSerializer, CommentSerializer)

def visible_projects(user):
    if is_admin(user):
        return Project.objects.all()
    return Project.objects.filter(Q(owner=user) | Q(members=user)).distinct()

class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    search_fields = ["name", "description"]
    ordering_fields = ["name", "created_at"]
    permission_classes = [ProjectPermission]

    def get_queryset(self):
        return visible_projects(self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    filterset_fields = ["project", "status", "assignee"]
    search_fields = ["title"]
    ordering_fields = ["created_at", "status"]
    permission_classes = [DeleteByLead]

    def get_queryset(self):
        return Task.objects.filter(project__in=visible_projects(self.request.user))

class IssueViewSet(viewsets.ModelViewSet):
    serializer_class = IssueSerializer
    filterset_fields = ["project", "priority", "is_open"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at"]
    permission_classes = [DeleteByLead]

    def get_queryset(self):
        return Issue.objects.filter(project__in=visible_projects(self.request.user))

    def perform_create(self, serializer):
        serializer.save(reporter=self.request.user)

class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    filterset_fields = ["issue"]
    search_fields = ["text"]
    ordering_fields = ["created_at"]
    permission_classes = [AuthorCanEdit]

    def get_queryset(self):
        return Comment.objects.filter(
            issue__project__in=visible_projects(self.request.user))

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)