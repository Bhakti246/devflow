from rest_framework import permissions

def is_admin(user):
    return user.is_superuser or user.role == "admin"

def is_manager(user):
    return is_admin(user) or user.role == "manager"

class ProjectPermission(permissions.IsAuthenticated):
    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False
        return request.method != "POST" or is_manager(request.user)

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS or is_admin(request.user):
            return True
        return obj.owner == request.user and is_manager(request.user)

class DeleteByLead(permissions.IsAuthenticated):
    def has_object_permission(self, request, view, obj):
        if request.method != "DELETE":
            return True
        return is_admin(request.user) or obj.project.owner == request.user

class AuthorCanEdit(permissions.IsAuthenticated):
    def has_object_permission(self, request, view, obj):
        return (request.method in permissions.SAFE_METHODS
                or obj.author == request.user or is_admin(request.user))