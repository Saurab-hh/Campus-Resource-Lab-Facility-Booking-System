
from django.db.models import Q

from .models import Booking, TimetableEntry


def check_booking_conflicts(
    *,
    resource,
    date,
    start_time,
    end_time,
    faculty=None,
    student_group=None,
    exclude_booking_id=None
):
    conflicts = []

    overlap_filter = Q(
        date=date,
        start_time__lt=end_time,
        end_time__gt=start_time
    )

    sources = [
        (Booking, 'booking'),
        (TimetableEntry, 'timetable')
    ]

    for model, source in sources:

        queryset = model.objects.filter(overlap_filter)

        if model == Booking:
            queryset = queryset.filter(status='APPROVED')

            if exclude_booking_id is not None:
                queryset = queryset.exclude(
                    id=exclude_booking_id
                )
        else:
            queryset = queryset.filter(is_active=True)

        if queryset.filter(resource=resource).exists():
            conflicts.append(
                f"Room is already occupied by an existing {source}."
            )

        if faculty and queryset.filter(faculty=faculty).exists():
            conflicts.append(
                f"Faculty already has another class during this time ({source})."
            )

        if student_group and queryset.filter(student_group=student_group).exists():
            conflicts.append(
                f"Student group already has another class during this time ({source})."
            )

    return conflicts
