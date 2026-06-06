from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    MemberViewSet,
    EventViewSet,
    EventRegistrationViewSet,
    EnquiryViewSet,
    BestPerformingMemberViewSet
)

router = DefaultRouter()

router.register(r'members', MemberViewSet)
router.register(r'events', EventViewSet)
router.register(r'registrations', EventRegistrationViewSet)
router.register(r'enquiries', EnquiryViewSet)
router.register(r'best-members', BestPerformingMemberViewSet)

urlpatterns = [
    path('', include(router.urls)),
]