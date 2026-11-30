from django.db import models
class Resource(models.Model):

    RESOURCE_TYPES = [
        ('CLASSROOM', 'Classroom'),
        ('LAB', 'Laboratory'),
        ('SEMINAR_HALL', 'Seminar Hall'),
        ('CONFERENCE_ROOM', 'Conference Room'),
        ('EQUIPMENT', 'Equipment'),
    ]

    name = models.CharField(max_length=100)
    resource_type = models.CharField(
        max_length=20,
        choices=RESOURCE_TYPES
    )
    location = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.location}"
