from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from accounts.views import RegisterView, MeView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/register/", RegisterView.as_view()),
    path("api/auth/login/", TokenObtainPairView.as_view()),
    path("api/auth/refresh/", TokenRefreshView.as_view()),
    path("api/auth/me/", MeView.as_view()),
]

from django.urls import include
from rest_framework.routers import DefaultRouter
from tracker.views import ProjectViewSet, TaskViewSet

router = DefaultRouter()
router.register("projects", ProjectViewSet, basename="project")
router.register("tasks", TaskViewSet, basename="task")
from tracker.views import IssueViewSet, CommentViewSet
router.register("issues", IssueViewSet, basename="issue")
router.register("comments", CommentViewSet, basename="comment")
from tracker.views import ActivityViewSet
router.register("activities", ActivityViewSet, basename="activity")
urlpatterns += [path("api/", include(router.urls))]
urlpatterns += [path("api-auth/", include("rest_framework.urls"))]