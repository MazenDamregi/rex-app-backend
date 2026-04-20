from django.db import models
from users.models import User
from projects.models import Project

class Issue(models.Model):
    class Status(models.TextChoices):
        OPEN = 'OPEN', 'Open'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        RESOLVED = 'RESOLVED', 'Resolved'
        CLOSED = 'CLOSED', 'Closed'
    
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='issues'
    )
    description = models.TextField()
    date = models.DateField()
    build = models.CharField(
        max_length=100,
        blank=True,
    )
    cie_assembly_ref = models.CharField(
        max_length=255,
        blank=True
    )
    quantity = models.IntegerField(default=1)
    root_cause = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN
    )
    photo = models.ImageField(upload_to='issues/', blank=True, null=True)
    reported_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='reported_issues'
    )
    is_archived = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Issue #{self.id} - {self.description[:50]}"