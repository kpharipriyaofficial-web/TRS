from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.translation import gettext_lazy as _


# ──────────────────────────────────────────────
# Validators
# ──────────────────────────────────────────────

YEAR_VALIDATORS = [
    MinValueValidator(1, message=_("Year must be at least 1.")),
    MaxValueValidator(4, message=_("Year cannot exceed 4.")),
]


# ──────────────────────────────────────────────
# Upload path helpers
# ──────────────────────────────────────────────

def profile_photo_upload_path(instance, filename):
    """Uploads to: media/profile_photos/<member_name>/<filename>"""
    return f"profile_photos/{instance.name}/{filename}"


def brochure_upload_path(instance, filename):
    """Uploads to: media/brochures/<event_name>/<filename>"""
    return f"brochures/{instance.event_name}/{filename}"


def certificate_upload_path(instance, filename):
    """Uploads to: media/certificates/<member_name>/<filename>"""
    return f"certificates/{instance.member.name}/{filename}"


# ──────────────────────────────────────────────
# 1. Member
# ──────────────────────────────────────────────

class Member(models.Model):
    """
    Represents a Robotics Club member.
    Skills are stored as a JSON array for easy frontend consumption.
    """

    class Role(models.TextChoices):
        PRESIDENT       = "President",       _("President")
        VICE_PRESIDENT  = "Vice President",  _("Vice President")
        SECRETARY       = "Secretary",       _("Secretary")
        TREASURER       = "Treasurer",       _("Treasurer")
        LEAD            = "Lead",            _("Lead")
        MEMBER          = "Member",          _("Member")

    name            = models.CharField(
                          max_length=100,
                          verbose_name=_("Full Name"),
                      )
    department      = models.CharField(
                          max_length=100,
                          verbose_name=_("Department"),
                      )
    year            = models.PositiveIntegerField(
                          validators=YEAR_VALIDATORS,
                          verbose_name=_("Year of Study"),
                          help_text=_("Academic year (1–4)."),
                      )
    role            = models.CharField(
                          max_length=50,
                          choices=Role.choices,
                          default=Role.MEMBER,
                          verbose_name=_("Club Role"),
                      )
    skills          = models.JSONField(
                          default=list,
                          blank=True,
                          verbose_name=_("Skills"),
                          help_text=_('JSON array of skill strings, e.g. ["Python", "ROS", "CAD"].'),
                      )
    profile_photo   = models.ImageField(
                          upload_to=profile_photo_upload_path,
                          blank=True,
                          null=True,
                          verbose_name=_("Profile Photo"),
                      )
    is_active       = models.BooleanField(
                          default=True,
                          verbose_name=_("Active Member"),
                          help_text=_("Uncheck to soft-delete without removing the record."),
                      )
    created_at      = models.DateTimeField(auto_now_add=True, verbose_name=_("Created At"))
    updated_at      = models.DateTimeField(auto_now=True,     verbose_name=_("Updated At"))

    class Meta:
        verbose_name        = _("Member")
        verbose_name_plural = _("Members")
        ordering            = ["name"]
        indexes             = [
            models.Index(fields=["department"], name="idx_member_department"),
            models.Index(fields=["role"],       name="idx_member_role"),
            models.Index(fields=["is_active"],  name="idx_member_is_active"),
        ]

    def __str__(self):
        return f"{self.name} — {self.role} ({self.department}, Year {self.year})"


# ──────────────────────────────────────────────
# 2. Event
# ──────────────────────────────────────────────

class Event(models.Model):
    """
    Represents a Robotics Club event such as workshops,
    competitions, or seminars.
    """

    event_name  = models.CharField(
                      max_length=200,
                      verbose_name=_("Event Name"),
                  )
    description = models.TextField(
                      verbose_name=_("Description"),
                  )
    date        = models.DateTimeField(
                      verbose_name=_("Event Date & Time"),
                  )
    venue       = models.CharField(
                      max_length=200,
                      verbose_name=_("Venue"),
                  )
    brochure    = models.FileField(
                      upload_to=brochure_upload_path,
                      blank=True,
                      null=True,
                      verbose_name=_("Brochure"),
                      help_text=_("Upload a PDF or image brochure for this event."),
                  )
    is_active   = models.BooleanField(
                      default=True,
                      verbose_name=_("Active Event"),
                      help_text=_("Uncheck to hide the event without deleting it."),
                  )
    created_at  = models.DateTimeField(auto_now_add=True, verbose_name=_("Created At"))
    updated_at  = models.DateTimeField(auto_now=True,     verbose_name=_("Updated At"))

    class Meta:
        verbose_name        = _("Event")
        verbose_name_plural = _("Events")
        ordering            = ["-date"]
        indexes             = [
            models.Index(fields=["-date"],     name="idx_event_date"),
            models.Index(fields=["is_active"], name="idx_event_is_active"),
        ]

    def __str__(self):
        return f"{self.event_name} — {self.date.strftime('%d %b %Y')}"


# ──────────────────────────────────────────────
# 3. EventRegistration
# ──────────────────────────────────────────────

class EventRegistration(models.Model):
    """
    Records a student's registration for a specific event.
    A student (identified by email) can register for the same
    event only once, enforced by the UniqueConstraint below.
    """

    student_name    = models.CharField(
                          max_length=100,
                          verbose_name=_("Student Name"),
                      )
    email           = models.EmailField(
                          verbose_name=_("Email Address"),
                      )
    department      = models.CharField(
                          max_length=100,
                          verbose_name=_("Department"),
                      )
    year            = models.PositiveIntegerField(
                          validators=YEAR_VALIDATORS,
                          verbose_name=_("Year of Study"),
                          help_text=_("Academic year (1–4)."),
                      )
    event           = models.ForeignKey(
                          Event,
                          on_delete=models.CASCADE,
                          related_name="registrations",
                          verbose_name=_("Registered Event"),
                      )
    registered_at   = models.DateTimeField(
                          auto_now_add=True,
                          verbose_name=_("Registered At"),
                      )

    class Meta:
        verbose_name        = _("Event Registration")
        verbose_name_plural = _("Event Registrations")
        ordering            = ["-registered_at"]
        constraints         = [
            models.UniqueConstraint(
                fields=["email", "event"],
                name="unique_registration_per_event",
                violation_error_message=_(
                    "This email address is already registered for the selected event."
                ),
            )
        ]
        indexes             = [
            models.Index(fields=["email"],          name="idx_registration_email"),
            models.Index(fields=["event"],          name="idx_registration_event"),
            models.Index(fields=["-registered_at"], name="idx_registration_date"),
        ]

    def __str__(self):
        return f"{self.student_name} ({self.email}) → {self.event.event_name}"


# ──────────────────────────────────────────────
# 4. Enquiry
# ──────────────────────────────────────────────

class Enquiry(models.Model):
    """
    Stores general enquiries submitted through the contact form.
    The is_resolved flag provides a lightweight admin workflow
    to track whether the query has been addressed.
    """

    name        = models.CharField(
                      max_length=100,
                      verbose_name=_("Name"),
                  )
    email       = models.EmailField(
                      verbose_name=_("Email Address"),
                  )
    message     = models.TextField(
                      verbose_name=_("Message"),
                  )
    is_resolved = models.BooleanField(
                      default=False,
                      verbose_name=_("Resolved"),
                      help_text=_("Mark as resolved once the enquiry has been addressed."),
                  )
    created_at  = models.DateTimeField(auto_now_add=True, verbose_name=_("Submitted At"))

    class Meta:
        verbose_name        = _("Enquiry")
        verbose_name_plural = _("Enquiries")
        ordering            = ["-created_at"]
        indexes             = [
            models.Index(fields=["is_resolved"], name="idx_enquiry_is_resolved"),
            models.Index(fields=["-created_at"], name="idx_enquiry_created_at"),
        ]

    def __str__(self):
        status = "✓ Resolved" if self.is_resolved else "⏳ Pending"
        return f"Enquiry from {self.name} ({self.email}) — {status}"


# ──────────────────────────────────────────────
# 5. BestPerformingMember
# ──────────────────────────────────────────────

class BestPerformingMember(models.Model):
    """
    Highlights outstanding members with a specific achievement.
    One member can hold multiple achievements over time.
    """

    member              = models.ForeignKey(
                              Member,
                              on_delete=models.CASCADE,
                              related_name="achievements",
                              verbose_name=_("Member"),
                          )
    achievement_title   = models.CharField(
                              max_length=200,
                              verbose_name=_("Achievement Title"),
                          )
    description         = models.TextField(
                              verbose_name=_("Description"),
                          )
    certificate_image   = models.ImageField(
                              upload_to=certificate_upload_path,
                              blank=True,
                              null=True,
                              verbose_name=_("Certificate / Image"),
                              help_text=_("Upload the certificate or a relevant image for this achievement."),
                          )
    awarded_on          = models.DateField(
                              verbose_name=_("Awarded On"),
                          )
    created_at          = models.DateTimeField(auto_now_add=True, verbose_name=_("Created At"))

    class Meta:
        verbose_name        = _("Best Performing Member")
        verbose_name_plural = _("Best Performing Members")
        ordering            = ["-awarded_on"]
        indexes             = [
            models.Index(fields=["member"],      name="idx_achievement_member"),
            models.Index(fields=["-awarded_on"], name="idx_achievement_awarded_on"),
        ]

    def __str__(self):
        return f"{self.member.name} — {self.achievement_title} ({self.awarded_on})"
