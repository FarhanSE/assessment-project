from django.db import models

from .models import User


class AdminUserManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_superuser=True)


class AdminUser(User):
    objects = AdminUserManager()

    class Meta:
        proxy = True
        verbose_name = "Admin User"
        verbose_name_plural = "Admin Users"


class RegularUserManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_superuser=False)


class RegularUser(User):
    objects = RegularUserManager()

    class Meta:
        proxy = True
        verbose_name = "Regular User"
        verbose_name_plural = "Regular Users"
