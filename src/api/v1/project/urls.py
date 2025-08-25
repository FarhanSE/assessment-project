from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .project import ProjectViewSet
from .task import TaskViewSet

router = DefaultRouter()
router.register(r"projects", ProjectViewSet, basename="projects")
router.register(r"tasks", TaskViewSet, basename="tasks")

urlpatterns = [
    path("", include(router.urls)),
]
