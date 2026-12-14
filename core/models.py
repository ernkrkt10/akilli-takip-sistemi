from django.db import models
from django.contrib.auth.models import User


class Appointment(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    doctor_or_clinic = models.CharField(max_length=200)
    reason = models.TextField()

    def __str__(self):
        return f"{self.doctor_or_clinic} - {self.date} {self.time}"


class MedicationPlan(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='medication_plans')
    medication_name = models.CharField(max_length=200)
    instructions = models.TextField()
    planned_times = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.medication_name} ({self.planned_times})"


class DoseStatusRecord(models.Model):
    STATUS_CHOICES = [
        ('Taken', 'Taken'),
        ('Skipped', 'Skipped'),
        ('Postponed', 'Postponed'),
    ]

    plan = models.ForeignKey(MedicationPlan, on_delete=models.CASCADE, related_name='dose_records')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.plan.medication_name} - {self.status} ({self.recorded_at:%Y-%m-%d %H:%M})"