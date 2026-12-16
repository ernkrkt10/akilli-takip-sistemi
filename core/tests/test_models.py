from datetime import date, time
from django.test import TestCase
from django.contrib.auth.models import User
from core.models import Appointment, MedicationPlan, DoseStatusRecord
from django.core.exceptions import ValidationError
from django.db import IntegrityError



class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testpatient', password='password123')
        self.appointment = Appointment.objects.create(
            owner=self.user,
            date=date(2026, 12, 20),
            time=time(10, 30),
            doctor_or_clinic='Dr. Demir',
            reason='Kontrol'
        )
        self.plan = MedicationPlan.objects.create(
            owner=self.user,
            medication_name='Parol 500mg',
            instructions='Gunde 2 kez',
            planned_times='08:00, 20:00'
        )
        self.dose = DoseStatusRecord.objects.create(
            plan=self.plan,
            status='Taken'
        )

    def test_models_creation_and_str(self):
        self.assertEqual(str(self.appointment), 'Dr. Demir - 2026-12-20 10:30:00')
        self.assertEqual(str(self.plan), 'Parol 500mg (08:00, 20:00)')
        self.assertIn('Parol 500mg - Taken', str(self.dose))

    def test_cascade_deletion(self):
        self.user.delete()
        self.assertEqual(Appointment.objects.count(), 0)
        self.assertEqual(MedicationPlan.objects.count(), 0)
        self.assertEqual(DoseStatusRecord.objects.count(), 0)

    def test_model_validation_error(self):
        invalid_appt = Appointment(owner=self.user)
        invalid_dose = DoseStatusRecord(plan=self.plan, status='WrongStatus')

        with self.assertRaises(ValidationError):
            invalid_appt.full_clean()
        with self.assertRaises(ValidationError):
            invalid_dose.full_clean()

    def test_database_integrity_error(self):
        with self.assertRaises(IntegrityError):
            Appointment.objects.create(
                owner=None,
                date=date(2026, 12, 20),
                time=time(10, 30),
                doctor_or_clinic='Dr. Demir',
                reason='Kontrol'
            )
