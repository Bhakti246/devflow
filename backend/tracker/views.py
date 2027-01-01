from django.db.models import Q
from rest_framework import viewsets
from .activity import ActivityLogMixin
from .models import Project, Task, Issue, Comment, Activity
from .permissions import ProjectPermission, DeleteByLead, AuthorCanEdit, is_admin
from .serializers import (ProjectSerializer, TaskSerializer, IssueSerializer,
                          CommentSerializer, ActivitySerializer)

def visible_projects(user):
    if is_admin(user):
        return Project.objects.all()
    return Project.objects.filter(Q(owner=user) | Q(members=user)).distinct()

class ProjectViewSet(ActivityLogMixin, viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [ProjectPermission]
    search_fields = ["name", "description"]
    ordering_fields = ["name", "created_at"]

    def get_queryset(self):
        return visible_projects(self.request.user)

    def save_kwargs(self):
        return {"owner": self.request.user}

class TaskViewSet(ActivityLogMixin, viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [DeleteByLead]
    filterset_fields = ["project", "status", "assignee"]
    search_fields = ["title"]
    ordering_fields = ["created_at", "status"]

    def get_queryset(self):
        return Task.objects.filter(project__in=visible_projects(self.request.user))

class IssueViewSet(ActivityLogMixin, viewsets.ModelViewSet):
    serializer_class = IssueSerializer
    permission_classes = [DeleteByLead]
    filterset_fields = ["project", "priority", "is_open"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at"]

    def get_queryset(self):
        return Issue.objects.filter(project__in=visible_projects(self.request.user))

    def save_kwargs(self):
        return {"reporter": self.request.user}

class CommentViewSet(ActivityLogMixin, viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [AuthorCanEdit]
    filterset_fields = ["issue"]
    search_fields = ["text"]
    ordering_fields = ["created_at"]

    def get_queryset(self):
        return Comment.objects.filter(
            issue__project__in=visible_projects(self.request.user))

    def save_kwargs(self):
        return {"author": self.request.user}

class ActivityViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ActivitySerializer
    filterset_fields = ["project"]

    def get_queryset(self):
        return Activity.objects.filter(
            project__in=visible_projects(self.request.user))