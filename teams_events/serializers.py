from rest_framework import serializers
from .models import (
    Member,
    Event,
    EventRegistration,
    Enquiry,
    BestPerformingMember
)

class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = '__all__'

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'

class EventRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventRegistration
        fields = '__all__'

class EnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = Enquiry
        fields = '__all__'

class BestPerformingMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = BestPerformingMember
        fields = '__all__'