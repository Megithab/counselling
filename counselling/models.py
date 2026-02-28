from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
import uuid

class Region(models.Model):
    name = models.CharField(max_length=40, unique=True)
    code = models.CharField(max_length=2, unique=True)

    def __str__(self):
        return self.name

class City(models.Model):
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='cities')
    name   = models.CharField(max_length=60)

    class Meta:
        unique_together = ('region', 'name')

    def __str__(self):
        return f"{self.name}, {self.region}"

class Speciality(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Specialities"

    def __str__(self):
        return self.name

class Counsellor(models.Model):
    DEGREE_CHOICES = [
        ("BA", "Bachelor of Arts"), ("BSc", "Bachelor of Science"),
        ("MA", "Master of Arts"),   ("MSc", "Master of Science"),
        ("PhD", "Doctor of Philosophy"), ("PsyD", "Doctor of Psychology"),
    ]
    id            = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name    = models.CharField(max_length=50)
    last_name     = models.CharField(max_length=50)
    email         = models.EmailField(unique=True)
    phone         = models.CharField(max_length=20, blank=True)
    degree        = models.CharField(max_length=4, choices=DEGREE_CHOICES)
    bio           = models.TextField(blank=True)
    city          = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, related_name='counsellors')
    specialities  = models.ManyToManyField(Speciality, blank=True, related_name='counsellors')
    hourly_rate   = models.DecimalField(max_digits=6, decimal_places=2, validators=[MinValueValidator(0)])
    is_available  = models.BooleanField(default=True)
    avatar        = models.ImageField(upload_to='avatars/', blank=True)
    created_at    = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class AvailabilitySlot(models.Model):
    DAY_CHOICES = [(i, d) for i, d in enumerate(
        ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])]
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    counsellor  = models.ForeignKey(Counsellor, on_delete=models.CASCADE, related_name='slots')
    day         = models.PositiveSmallIntegerField(choices=DAY_CHOICES)
    start_time  = models.TimeField()
    end_time    = models.TimeField()
    is_booked   = models.BooleanField(default=False)

    class Meta:
        unique_together = ('counsellor', 'day', 'start_time')
        ordering = ['day', 'start_time']

    def __str__(self):
        return f"{self.counsellor} | {self.get_day_display()} {self.start_time}-{self.end_time}"
# ---------  existing models above this line  ---------

class CounselingFacility(models.Model):
    facility_name = models.CharField(max_length=200)
    region        = models.CharField(max_length=60)
    phone         = models.CharField(max_length=20, blank=True)
    service_type  = models.CharField(max_length=50)
    staff_count   = models.PositiveIntegerField()
    latitude      = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude     = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    operational   = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.facility_name} ({self.region})"