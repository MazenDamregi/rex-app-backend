from django.db import models
from users.models import User # this line is added to import the user model from the users app

class Project(models.Model):
    class Status(models.TextChoices): # models.Model = “make this class a database table”
        # and models.TextChoices = “this class will be used to define choices for a CharField”              
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        VALIDATED = 'VALIDATED', 'Validated'
        NOT_VALIDATED = 'NOT_VALIDATED', 'Not Validated'

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status = models.CharField(
        max_length = 20,
        choices = Status.choices,
        default = Status.IN_PROGRESS
    )
    project_manager = models.ForeignKey( # this line is added to create a foreign key relationship between the Project model and the User model.
        # It means that each project can have one project manager,
        # and if the project manager is deleted, the project will not be deleted but the project_manager field will be set to null.
        User,
        on_delete = models.SET_NULL,
        null = True, # this line is added to allow the project_manager field to be null,
        # which means that a project can exist without a project manager.
        related_name = 'managed_projects' # this line is added to allow us to access the projects managed by a user using the related name 'managed_projects'.
        # For example, if we have a user object called user,
        # we can access the projects managed by that user using user.managed_projects.all()
    )
    members = models.ManyToManyField(
        User,
        related_name='projects',
        blank=True
    )
    is_archived = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
