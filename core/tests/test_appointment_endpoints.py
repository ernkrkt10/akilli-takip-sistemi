import datetime
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from core.models import Appointment
from django.utils import timezone

class AppointmentEndpointsIntegrationTest(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(
            username='patient_a',
            email='a@example.com',
            password='PasswordA123!',
        )
        self.user_b = User.objects.create_user(
            username='patient_b',
            email='b@example.com',
            password='PasswordB123!',
        )
        self.appointment_a = Appointment.objects.create(
            owner=self.user_a,
            date=datetime.date(2026, 12, 20),
            time=datetime.time(10, 30),
            doctor_or_clinic='Dr. Ayşe Yılmaz - Kardiyoloji',
            reason='Rutin kontrol',
        )
        self.appointment_b = Appointment.objects.create(
            owner=self.user_b,
            date=datetime.date(2026, 12, 22),
            time=datetime.time(14, 0),
            doctor_or_clinic='Dr. Mehmet Kaya - Dahiliye',
            reason='Kan tahlili sonucu',
        )

    def test_unauthenticated_user_redirected_to_login(self):
        response = self.client.get(reverse('appointment_list'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)

    def test_authenticated_user_sees_only_own_appointments(self):
        self.client.login(username='patient_a', password='PasswordA123!')
        response = self.client.get(reverse('appointment_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dr. Ayşe Yılmaz - Kardiyoloji')
        self.assertNotContains(response, 'Dr. Mehmet Kaya - Dahiliye')

    def test_create_appointment_assigns_owner_and_redirects(self):
        self.client.login(username='patient_a', password='PasswordA123!')
        data = {
            'date': (timezone.localdate() + datetime.timedelta(days=8)).isoformat(),
            'time': '09:15',
            'doctor_or_clinic': 'Acıbadem Göz Kliniği',
            'reason': 'Göz muayenesi',
        }
        response = self.client.post(reverse('appointment_create'), data=data)
        self.assertEqual(response.status_code, 302)
        created = Appointment.objects.get(doctor_or_clinic='Acıbadem Göz Kliniği')
        self.assertEqual(created.owner, self.user_a)

    def test_update_own_appointment_succeeds(self):
        self.client.login(username='patient_a', password='PasswordA123!')
        data = {
            'date': (timezone.localdate() + datetime.timedelta(days=5)).isoformat(),
            'time': '11:00',
            'doctor_or_clinic': 'Dr. Ayşe Yılmaz - Kardiyoloji',
            'reason': 'Güncellenmiş kontrol',
        }
        response = self.client.post(
            reverse('appointment_update', kwargs={'pk': self.appointment_a.pk}),
            data=data,
        )
        self.assertEqual(response.status_code, 302)
        self.appointment_a.refresh_from_db()
        self.assertEqual(self.appointment_a.reason, 'Güncellenmiş kontrol')

    def test_cannot_update_or_delete_other_users_appointment(self):
        self.client.login(username='patient_a', password='PasswordA123!')
        update_resp = self.client.get(
            reverse('appointment_update', kwargs={'pk': self.appointment_b.pk})
        )
        delete_resp = self.client.post(
            reverse('appointment_delete', kwargs={'pk': self.appointment_b.pk})
        )
        self.assertEqual(update_resp.status_code, 404)
        self.assertEqual(delete_resp.status_code, 404)
        self.assertTrue(Appointment.objects.filter(pk=self.appointment_b.pk).exists())

    def test_delete_own_appointment_succeeds(self):
        self.client.login(username='patient_a', password='PasswordA123!')
        response = self.client.post(
            reverse('appointment_delete', kwargs={'pk': self.appointment_a.pk})
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Appointment.objects.filter(pk=self.appointment_a.pk).exists())

    def test_create_appointment_with_past_date_is_rejected(self):
        self.client.login(username='patient_a', password='PasswordA123!')
        yesterday = timezone.localdate() - datetime.timedelta(days=1)
        data = {
            'date': yesterday.isoformat(),
            'time': '09:15',
            'doctor_or_clinic': 'Geçmiş Klinik',
            'reason': 'Dün için randevu',
        }
        response = self.client.post(reverse('appointment_create'), data=data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Appointment.objects.filter(doctor_or_clinic='Geçmiş Klinik').exists())
        self.assertContains(response, 'Appointment date cannot be in the past.')