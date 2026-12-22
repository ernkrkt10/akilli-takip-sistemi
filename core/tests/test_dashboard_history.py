import datetime
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from core.models import Appointment, DoseStatusRecord, MedicationPlan


class DashboardAndHistoryIntegrationTest(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(
            username='dash_user_a',
            email='dash_a@example.com',
            password='PasswordA123!',
        )
        self.user_b = User.objects.create_user(
            username='dash_user_b',
            email='dash_b@example.com',
            password='PasswordB123!',
        )

        today = timezone.localdate()
        self.upcoming_appt = Appointment.objects.create(
            owner=self.user_a,
            date=today + datetime.timedelta(days=3),
            time=datetime.time(10, 0),
            doctor_or_clinic='Dr. Selin Demir - Kardiyoloji',
            reason='Gelecek kontrol',
        )
        self.past_appt = Appointment.objects.create(
            owner=self.user_a,
            date=today - datetime.timedelta(days=5),
            time=datetime.time(14, 30),
            doctor_or_clinic='Dr. Can Yılmaz - Dahiliye',
            reason='Geçmiş muayene',
        )
        self.other_user_appt = Appointment.objects.create(
            owner=self.user_b,
            date=today + datetime.timedelta(days=2),
            time=datetime.time(11, 0),
            doctor_or_clinic='Dr. Gizli Klinik',
            reason='Başka kullanıcı randevusu',
        )

        self.plan_a = MedicationPlan.objects.create(
            owner=self.user_a,
            medication_name='Coraspin 100mg',
            instructions='Sabah tok karnına 1 tablet',
            planned_times='09:00',
        )
        self.plan_b = MedicationPlan.objects.create(
            owner=self.user_b,
            medication_name='Başka İlaç 500mg',
            instructions='Akşam 1 tablet',
            planned_times='21:00',
        )

        self.dose_a = DoseStatusRecord.objects.create(plan=self.plan_a, status='Taken')
        self.dose_b = DoseStatusRecord.objects.create(plan=self.plan_b, status='Skipped')

    def test_unauthenticated_users_redirected_from_dashboard_and_history(self):
        dash_resp = self.client.get(reverse('dashboard'))
        hist_resp = self.client.get(reverse('history'))
        self.assertEqual(dash_resp.status_code, 302)
        self.assertIn(reverse('login'), dash_resp.url)
        self.assertEqual(hist_resp.status_code, 302)
        self.assertIn(reverse('login'), hist_resp.url)

    def test_dashboard_shows_only_upcoming_appointments_and_own_plans(self):
        self.client.login(username='dash_user_a', password='PasswordA123!')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dr. Selin Demir - Kardiyoloji')
        self.assertNotContains(response, 'Dr. Can Yılmaz - Dahiliye')
        self.assertNotContains(response, 'Dr. Gizli Klinik')
        self.assertContains(response, 'Coraspin 100mg')
        self.assertNotContains(response, 'Başka İlaç 500mg')

    def test_history_shows_only_past_appointments_and_own_dose_records(self):
        self.client.login(username='dash_user_a', password='PasswordA123!')
        response = self.client.get(reverse('history'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dr. Can Yılmaz - Dahiliye')
        self.assertNotContains(response, 'Dr. Selin Demir - Kardiyoloji')
        self.assertNotContains(response, 'Dr. Gizli Klinik')
        self.assertContains(response, 'Coraspin 100mg')
        self.assertContains(response, 'Taken')
        self.assertNotContains(response, 'Başka İlaç 500mg')