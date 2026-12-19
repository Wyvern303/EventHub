from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class EmailManager(BaseUserManager):
    def create_user(self, email, password=None, **fields):
        if not email:
            raise ValueError("Email is required")
        user = self.model(email=self.normalize_email(email), **fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **fields):
        fields.setdefault('is_staff', True)
        fields.setdefault('is_superuser', True)
        if not fields['is_staff'] or not fields['is_superuser']:
            raise ValueError("Superusers require staff and superuser flags")
        return self.create_user(email, password, **fields)


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    objects = EmailManager()
