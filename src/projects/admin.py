from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .managers import AdminUser, RegularUser
from .models import Project, Task, User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ("id", "email", "username", "is_staff", "is_superuser", "is_deleted")
    list_filter = ("is_staff", "is_superuser", "is_deleted")
    search_fields = ("email", "username")
    ordering = ("id",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    model = Project
    list_display = ("id", "name", "owner", "created_at", "updated_at", "is_deleted")
    list_filter = ("is_deleted", "owner")
    search_fields = ("name", "owner__email")
    ordering = ("id",)


admin.site.register(Task)


class TaskAdmin(admin.ModelAdmin):
    model = Task
    list_display = (
        "id",
        "title",
        "project",
        "assignee",
        "created_at",
        "updated_at",
        "is_deleted",
    )
    list_filter = ("is_deleted", "project", "assignee")
    search_fields = ("title", "project__name", "assignee__email")
    ordering = ("id",)
