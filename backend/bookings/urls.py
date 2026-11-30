
from django.urls import path

from .views import (
    BookingListCreateView,
    BookingReviewView,
    ResourceAvailabilityView,
    StudentGroupListView,
    TimetableListView,
    AdminDashboardView,
    BookingCancelView,
)

urlpatterns = [
    path('bookings/', BookingListCreateView.as_view(), name='booking-list-create'),
    path('bookings/<int:pk>/review/', BookingReviewView.as_view(), name='booking-review'),
    path('bookings/<int:pk>/cancel/', BookingCancelView.as_view(), name='booking-cancel'),
    path('student-groups/', StudentGroupListView.as_view(), name='student-group-list'),
    path('timetable/', TimetableListView.as_view(), name='timetable-list'),
    path('availability/',ResourceAvailabilityView.as_view(),name='resource-availability'),
    path('admin/dashboard/', AdminDashboardView.as_view(), name='admin-dashboard'),
    path('resources/availability/', ResourceAvailabilityView.as_view(), name='resource-availability'),
]
