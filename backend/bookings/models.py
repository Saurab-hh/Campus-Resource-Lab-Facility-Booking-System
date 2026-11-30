from django.conf import settings
from django.db import models
from django.db.models import Q, F


class StudentGroup(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=30, unique=True)
    department = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField()
    section = models.CharField(max_length=10, blank=True)
    strength = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.code} - {self.name}"


class Booking(models.Model):

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('CANCELLED', 'Cancelled'),
    ]

    resource = models.ForeignKey(
        'resources.Resource',
        on_delete=models.PROTECT,
        related_name='bookings'
    )

    requested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='booking_requests'
    )

    faculty = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='faculty_bookings',
        null=True,
        blank=True
    )

    student_group = models.ForeignKey(
        StudentGroup,
        on_delete=models.PROTECT,
        related_name='bookings',
        null=True,
        blank=True
    )

    subject = models.CharField(max_length=150)
    purpose = models.TextField()

    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='reviewed_bookings',
        null=True,
        blank=True
    )

    reviewed_at = models.DateTimeField(null=True, blank=True)
    rejection_reason = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['resource', 'date', 'status']),
            models.Index(fields=['faculty', 'date']),
            models.Index(fields=['student_group', 'date']),
        ]
        constraints = [
            models.CheckConstraint(
                condition=Q(end_time__gt=F('start_time')),
                name='booking_end_after_start'
            )
        ]

    def __str__(self):
        return f"{self.subject} - {self.date} ({self.status})"


class TimetableEntry(models.Model):

    CLASS_TYPE_CHOICES = [
        ('REGULAR', 'Regular Class'),
        ('MAKEUP', 'Makeup Class'),
    ]

    resource = models.ForeignKey(
        'resources.Resource',
        on_delete=models.PROTECT,
        related_name='timetable_entries'
    )

    faculty = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='timetable_entries'
    )

    student_group = models.ForeignKey(
        StudentGroup,
        on_delete=models.PROTECT,
        related_name='timetable_entries'
    )

    subject = models.CharField(max_length=150)

    class_type = models.CharField(
        max_length=10,
        choices=CLASS_TYPE_CHOICES,
        default='REGULAR'
    )

    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date', 'start_time']
        indexes = [
            models.Index(fields=['resource', 'date']),
            models.Index(fields=['faculty', 'date']),
            models.Index(fields=['student_group', 'date']),
        ]
        constraints = [
            models.CheckConstraint(
                condition=Q(end_time__gt=F('start_time')),
                name='timetable_end_after_start'
            )
        ]

    def __str__(self):
        return f"{self.subject} - {self.date} ({self.class_type})"