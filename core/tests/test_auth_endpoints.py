from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthEndpointsIntegrationTest(TestCase):
    def setUp(self):
        self.register_data = {
            'username': 'testpatient1',
            'email': 'patient1@example.com',
            'password1': 'CareTrack2026!',
            'password2': 'CareTrack2026!',
        }
        self.user = User.objects.create_user(
            username='existingpatient',
            email='existing@example.com',
            password='ExistingPass2026!',
        )

    def test_register_endpoint_creates_user_and_redirects(self):
        response = self.client.post(reverse('register'), data=self.register_data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username='testpatient1').exists())

    def test_register_endpoint_rejects_duplicate_email(self):
        duplicate_data = self.register_data.copy()
        duplicate_data['username'] = 'anotheruser'
        duplicate_data['email'] = 'existing@example.com'
        response = self.client.post(reverse('register'), data=duplicate_data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='anotheruser').exists())

    def test_login_endpoint_authenticates_and_redirects(self):
        response = self.client.post(
            reverse('login'),
            data={'username': 'existingpatient', 'password': 'ExistingPass2026!'},
        )
        self.assertEqual(response.status_code, 302)
        self.assertIn('_auth_user_id', self.client.session)

    def test_logout_endpoint_clears_session_and_redirects(self):
        self.client.login(username='existingpatient', password='ExistingPass2026!')
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, 302)
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_unauthenticated_redirect_on_protected_route(self):
        response = self.client.get('/admin/', follow=False)
        self.assertEqual(response.status_code, 302)