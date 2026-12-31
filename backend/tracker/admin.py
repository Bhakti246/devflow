from django.contrib import admin
from .models import Project, Task

admin.site.register(Project)
admin.site.register(Task)

from .models import Issue, Comment
admin.site.register(Issue)
admin.site.register(Comment)