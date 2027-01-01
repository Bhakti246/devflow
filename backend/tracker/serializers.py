from rest_framework import serializers
from .models import Project, Task

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = "__all__"
        read_only_fields = ["owner"]

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"

    def validate(self, data):
        user = self.context["request"].user
        project = data.get("project", getattr(self.instance, "project", None))
        assignee = data.get("assignee", getattr(self.instance, "assignee", None))

        def belongs(u):
            return u == project.owner or project.members.filter(pk=u.pk).exists()

        if not belongs(user):
            raise serializers.ValidationError("You are not part of this project.")
        if assignee and not belongs(assignee):
            raise serializers.ValidationError("Assignee must be a project member.")
        return data

from .models import Issue, Comment

def is_member(user, project):
    return user == project.owner or project.members.filter(pk=user.pk).exists()

class IssueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Issue
        fields = "__all__"
        read_only_fields = ["reporter"]

    def validate_project(self, project):
        if not is_member(self.context["request"].user, project):
            raise serializers.ValidationError("You are not part of this project.")
        return project

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = "__all__"
        read_only_fields = ["author"]

    def validate_issue(self, issue):
        if not is_member(self.context["request"].user, issue.project):
            raise serializers.ValidationError("You are not part of this project.")
        return issue


from .models import Activity

class ActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Activity
        fields = "__all__"