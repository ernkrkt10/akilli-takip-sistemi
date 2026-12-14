from datetime import date, time
from django.test import TestCase
from django.contrib.auth.models import User
from core.models import Appointment, MedicationPlan


class PrivacyIsolationTests(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(username='user_a', password='password123')
        self.user_b = User.objects.create_user(username='user_b', password='password123')

        self.appt_b = Appointment.objects.create(
            owner=self.user_b,
            date=date(2026, 12, 20),
            time=time(10, 0),
            doctor_or_clinic='Dr. Kaya',
            reason='Kontrol'
        )
        self.plan_b = MedicationPlan.objects.create(
            owner=self.user_b,
            medication_name='Aspirin 100mg',
            instructions='Gunde 1 kez',
            planned_times='09:00'
        )

    def test_user_a_cannot_access_or_modify_user_b_appointment(self):
        self.client.login(username='user_a', password='password123')

        # Kullanıcı A, Kullanıcı B'nin randevusunu düzenlemeye ve silmeye çalışır
        edit_res = self.client.post(f'/appointments/{self.appt_b.id}/edit/', {
            'date': '2026-12-21',
            'time': '11:00',
            'doctor_or_clinic': 'Hacked',
            'reason': 'Hacked'
        })
        delete_res = self.client.post(f'/appointments/{self.appt_b.id}/delete/')

        self.assertIn(edit_res.status_code, [403, 404])
        self.assertIn(delete_res.status_code, [403, 404])
        self.assertTrue(Appointment.objects.filter(id=self.appt_b.id).exists())

    def test_user_a_cannot_access_or_modify_user_b_medication_plan(self):
        self.client.login(username='user_a', password='password123')

        # Kullanıcı A, Kullanıcı B'nin ilaç planını düzenlemeye ve silmeye çalışır
        edit_res = self.client.post(f'/medications/{self.plan_b.id}/edit/', {
            'medication_name': 'Hacked',
            'instructions': 'Hacked',
            'planned_times': '00:00'
        })
        delete_res = self.client.post(f'/medications/{self.plan_b.id}/delete/')

        self.assertIn(edit_res.status_code, [403, 404])
        self.assertIn(delete_res.status_code, [403, 404])
        self.assertTrue(MedicationPlan.objects.filter(id=self.plan_b.id).exists())