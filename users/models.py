from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser): # AbstractUser actually already inherits from models.Model, the only difference between AbstractUser and models.Model
    # is that AbstractUser includes all the fields and methods of the default Django user model, while models.Model does not include any fields or methods by default.    
    class Role(models.TextChoices): # This class is called Role and it inherits from models.TextChoices. It defines three choices for the role field.
        TEAM_MEMBER = 'TEAM_MEMBER', 'Team Member'
        PROJECT_MANAGER = 'PROJECT_MANAGER', 'Project Manager'
        ADMIN = 'ADMIN', 'Administrator'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.TEAM_MEMBER)
    is_archived = models.BooleanField(default=False)


    def __str__(self):
        return f"{self.username} ({self.role})"
    


