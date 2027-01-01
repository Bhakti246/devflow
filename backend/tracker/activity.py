from .models import Activity, Comment, Project

class ActivityLogMixin:
    def save_kwargs(self):
        return {}

    def perform_create(self, serializer):
        serializer.save(**self.save_kwargs())
        self.log("created", serializer.instance)

    def perform_update(self, serializer):
        serializer.save()
        self.log("updated", serializer.instance)

    def perform_destroy(self, obj):
        self.log("deleted", obj)
        obj.delete()

    def log(self, action, obj):
        if isinstance(obj, Project):
            project = None if action == "deleted" else obj
        elif isinstance(obj, Comment):
            project = obj.issue.project
        else:
            project = obj.project
        Activity.objects.create(
            user=self.request.user, project=project,
            message=f"{action} {type(obj).__name__.lower()} #{obj.pk}")