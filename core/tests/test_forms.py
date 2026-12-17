import datetime
from django.utils import timezone
from django.test import TestCase
from core.forms import AppointmentForm, MedicationPlanForm


class AppointmentFormTests(TestCase):

    def test_empty_appointment_form_is_invalid(self):
        form = AppointmentForm(data={})

        self.assertFalse(form.is_valid())
        self.assertIn('date', form.errors)
        self.assertIn('time', form.errors)
        self.assertIn('doctor_or_clinic', form.errors)
        self.assertIn('reason', form.errors)

    def test_appointment_form_rejects_invalid_date(self):
        form = AppointmentForm(data={
            'date': 'invalid-date',
            'time': '10:30',
            'doctor_or_clinic': 'Dr. Demir',
            'reason': 'Routine checkup',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('date', form.errors)

    def test_appointment_form_rejects_past_date(self):
        yesterday = timezone.localdate() - datetime.timedelta(days=1)
        form = AppointmentForm(data={
            'date': yesterday.isoformat(),
            'time': '10:30',
            'doctor_or_clinic': 'Dr. Demir',
            'reason': 'Routine checkup',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('date', form.errors)

    def test_appointment_form_accepts_future_date(self):
        tomorrow = timezone.localdate() + datetime.timedelta(days=1)
        form = AppointmentForm(data={
            'date': tomorrow.isoformat(),
            'time': '10:30',
            'doctor_or_clinic': 'Dr. Demir',
            'reason': 'Routine checkup',
        })

        self.assertTrue(form.is_valid())
        


class MedicationPlanFormTests(TestCase):

    def test_empty_medication_form_is_invalid(self):
        form = MedicationPlanForm(data={})

        self.assertFalse(form.is_valid())
        self.assertIn('medication_name', form.errors)
        self.assertIn('instructions', form.errors)
        self.assertIn('planned_times', form.errors)

    def test_medication_form_rejects_missing_required_field(self):
        form = MedicationPlanForm(data={
            'medication_name': 'Parol 500mg',
            'instructions': '',
            'planned_times': '08:00, 20:00',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('instructions', form.errors)
