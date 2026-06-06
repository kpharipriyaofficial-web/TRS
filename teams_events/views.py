from rest_framework import viewsets

from .models import (
    Member,
    Event,
    EventRegistration,
    Enquiry,
    BestPerformingMember
)

from .serializers import (
    MemberSerializer,
    EventSerializer,
    EventRegistrationSerializer,
    EnquirySerializer,
    BestPerformingMemberSerializer
)


class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer


class EventRegistrationViewSet(viewsets.ModelViewSet):
    queryset = EventRegistration.objects.all()
    serializer_class = EventRegistrationSerializer


class EnquiryViewSet(viewsets.ModelViewSet):
    queryset = Enquiry.objects.all()
    serializer_class = EnquirySerializer


class BestPerformingMemberViewSet(viewsets.ModelViewSet):
    queryset = BestPerformingMember.objects.all()
    serializer_class = BestPerformingMemberSerializer
