from django.contrib.auth.models import AbstractUser
from django.db import models
from projects.mixins import CreatedAndUpdatedAtMixin


class User(AbstractUser, CreatedAndUpdatedAtMixin):
    """
    Custom User model extending AbstractUser.
    """

    email = models.EmailField(unique=True)
    is_deleted = models.BooleanField(default=False)
    invited_by = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="invited_users"
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def soft_delete(self):
        self.is_deleted = True
        self.save()
        
    def save(self, *args, **kwargs):
        if self.email:
            self.email = self.email.lower().strip()
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
