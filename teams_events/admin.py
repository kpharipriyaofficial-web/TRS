from django.contrib import admin
from .models import (
    Member,
    Event,
    EventRegistration,
    Enquiry,
    BestPerformingMember
)

admin.site.register(Member)
admin.site.register(Event)
admin.site.register(EventRegistration)
admin.site.register(Enquiry)
admin.site.register(BestPerformingMember)
