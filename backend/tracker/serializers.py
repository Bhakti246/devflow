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