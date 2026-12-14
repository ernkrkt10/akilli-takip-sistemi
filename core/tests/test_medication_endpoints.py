from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from core.models import DoseStatusRecord, MedicationPlan


class MedicationEndpointsIntegrationTest(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(
            username='med_patient_a',
            email='med_a@example.com',
            password='PasswordA123!',
        )
        self.user_b = User.objects.create_user(
            username='med_patient_b',
            email='med_b@example.com',
            password='PasswordB123!',
        )
        self.plan_a = MedicationPlan.objects.create(
            owner=self.user_a,
            medication_name='Parol 500mg',
            instructions='Sabah-akşam tok karnına 1 tablet',
            planned_times='08:00, 20:00',
        )
        self.plan_b = MedicationPlan.objects.create(
            owner=self.user_b,
            medication_name='Augmentin 1000mg',
            instructions='12 saatte bir 1 tablet',
            planned_times='09:00, 21:00',
        )

    def test_unauthenticated_user_redirected_to_login(self):
        response = self.client.get(reverse('medication_list'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)

    def test_authenticated_user_sees_only_own_medication_plans(self):
        self.client.login(username='med_patient_a', password='PasswordA123!')
        response = self.client.get(reverse('medication_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Parol 500mg')
        self.assertNotContains(response, 'Augmentin 1000mg')

    def test_create_medication_plan_assigns_owner_and_redirects(self):
        self.client.login(username='med_patient_a', password='PasswordA123!')
        data = {
            'medication_name': 'Majezik 100mg',
            'instructions': 'Ağrı olduğunda tok karnına 1 tablet',
            'planned_times': '13:00',
        }
        response = self.client.post(reverse('medication_create'), data=data)
        self.assertEqual(response.status_code, 302)
        created = MedicationPlan.objects.get(medication_name='Majezik 100mg')
        self.assertEqual(created.owner, self.user_a)

    def test_update_own_medication_plan_succeeds(self):
        self.client.login(username='med_patient_a', password='PasswordA123!')
        data = {
            'medication_name': 'Parol 500mg',
            'instructions': 'Günde 3 kez tok karnına 1 tablet',
            'planned_times': '08:00, 14:00, 20:00',
        }
        response = self.client.post(
            reverse('medication_update', kwargs={'pk': self.plan_a.pk}),
            data=data,
        )
        self.assertEqual(response.status_code, 302)
        self.plan_a.refresh_from_db()
        self.assertEqual(self.plan_a.planned_times, '08:00, 14:00, 20:00')

    def test_delete_own_medication_plan_succeeds(self):
        self.client.login(username='med_patient_a', password='PasswordA123!')
        response = self.client.post(
            reverse('medication_delete', kwargs={'pk': self.plan_a.pk})
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(MedicationPlan.objects.filter(pk=self.plan_a.pk).exists())

    def test_record_dose_status_creates_record_for_own_plan(self):
        self.client.login(username='med_patient_a', password='PasswordA123!')
        response = self.client.post(
            reverse('dose_record_create', kwargs={'pk': self.plan_a.pk}),
            data={'status': 'Taken'},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            DoseStatusRecord.objects.filter(plan=self.plan_a, status='Taken').exists()
        )

    def test_record_dose_status_ignores_invalid_choice(self):
        self.client.login(username='med_patient_a', password='PasswordA123!')
        response = self.client.post(
            reverse('dose_record_create', kwargs={'pk': self.plan_a.pk}),
            data={'status': 'InvalidStatus'},
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(DoseStatusRecord.objects.filter(plan=self.plan_a).exists())

    def test_cannot_modify_delete_or_record_dose_on_other_users_plan(self):
        self.client.login(username='med_patient_a', password='PasswordA123!')
        update_resp = self.client.get(
            reverse('medication_update', kwargs={'pk': self.plan_b.pk})
        )
        delete_resp = self.client.post(
            reverse('medication_delete', kwargs={'pk': self.plan_b.pk})
        )
        dose_resp = self.client.post(
            reverse('dose_record_create', kwargs={'pk': self.plan_b.pk}),
            data={'status': 'Skipped'},
        )
        self.assertEqual(update_resp.status_code, 404)
        self.assertEqual(delete_resp.status_code, 404)
        self.assertEqual(dose_resp.status_code, 404)
        self.assertTrue(MedicationPlan.objects.filter(pk=self.plan_b.pk).exists())
        self.assertFalse(DoseStatusRecord.objects.filter(plan=self.plan_b).exists())