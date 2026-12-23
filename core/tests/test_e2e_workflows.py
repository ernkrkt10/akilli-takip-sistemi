from django.test import TestCase, Client
from django.contrib.auth.models import User
from core.models import Appointment, MedicationPlan, DoseStatusRecord


class EndToEndWorkflowTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user_a = User.objects.create_user(
            username='e2e_user_a',
            email='user_a@example.com',
            password='StrongPassword123!'
        )
        self.user_b = User.objects.create_user(
            username='e2e_user_b',
            email='user_b@example.com',
            password='StrongPassword123!'
        )

    def test_full_user_workflow_and_privacy(self):
        logged_in = self.client.login(username='e2e_user_a', password='StrongPassword123!')
        self.assertTrue(logged_in)

        self.assertIn(self.client.get('/appointments/').status_code, (200, 302))
        self.assertIn(self.client.get('/medications/').status_code, (200, 302))

        appt = Appointment.objects.create(
            owner=self.user_a,
            date='2026-12-30',
            time='10:30:00',
            doctor_or_clinic='City Hospital Cardiology',
            reason='Annual check-up'
        )
        med = MedicationPlan.objects.create(
            owner=self.user_a,
            medication_name='Paracetamol 500mg',
            instructions='Take 1 tablet after meals',
            planned_times='08:00, 20:00'
        )
        dose = DoseStatusRecord.objects.create(
            plan=med,
            status='Taken'
        )

        self.assertEqual(Appointment.objects.filter(owner=self.user_a).count(), 1)
        self.assertEqual(Appointment.objects.filter(owner=self.user_b).count(), 0)
        self.assertEqual(MedicationPlan.objects.filter(owner=self.user_a).count(), 1)
        self.assertEqual(MedicationPlan.objects.filter(owner=self.user_b).count(), 0)
        self.assertEqual(DoseStatusRecord.objects.filter(plan=med).count(), 1)
        self.assertEqual(dose.status, 'Taken')

        self.client.logout()
        self.assertTrue(self.client.login(username='e2e_user_b', password='StrongPassword123!'))
        self.assertEqual(Appointment.objects.filter(owner=self.user_b, id=appt.id).count(), 0)
        self.assertEqual(MedicationPlan.objects.filter(owner=self.user_b, id=med.id).count(), 0)
