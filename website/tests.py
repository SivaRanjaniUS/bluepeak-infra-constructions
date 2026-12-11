from django.test import TestCase
from django.urls import reverse

from .models import Consultation


class HomePageTests(TestCase):

    def setUp(self):

        self.url = reverse('website:home')

        self.valid_data = {
            'name': 'Test Customer',
            'phone': '9876543210',
            'project_type': 'Residential',
            'location': 'Bangalore',
        }

    def test_home_page_loads(self):

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        self.assertTemplateUsed(
            response,
            'website/home.html'
        )

    def test_home_page_sections(self):

        response = self.client.get(self.url)

        self.assertContains(response, 'Our Services')
        self.assertContains(response, 'Why Choose Us')
        self.assertContains(response, 'How It Works')
        self.assertContains(response, 'What Our Clients Say')
        self.assertContains(response, 'Our Banking Partners')

    def test_valid_consultation(self):

        response = self.client.post(
            self.url,
            self.valid_data,
            follow=True
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            Consultation.objects.count(),
            1
        )

        self.assertContains(
            response,
            'Thank you! Our expert will contact you shortly.'
        )

    def test_invalid_phone(self):

        data = self.valid_data.copy()
        data['phone'] = '12345'

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            Consultation.objects.count(),
            0
        )

        self.assertContains(
            response,
            'Enter a valid 10-digit Indian mobile number.'
        )

    def test_missing_name(self):

        data = self.valid_data.copy()
        data['name'] = ''

        self.client.post(self.url, data)

        self.assertEqual(
            Consultation.objects.count(),
            0
        )

    def test_invalid_project_type(self):

        data = self.valid_data.copy()
        data['project_type'] = 'Invalid Project'

        self.client.post(self.url, data)

        self.assertEqual(
            Consultation.objects.count(),
            0
        )

    def test_invalid_location(self):

        data = self.valid_data.copy()
        data['location'] = 'Invalid City'

        self.client.post(self.url, data)

        self.assertEqual(
            Consultation.objects.count(),
            0
        )

    def test_default_consultation_status(self):

        self.client.post(self.url, self.valid_data)

        consultation = Consultation.objects.get()

        self.assertEqual(
            consultation.status,
            'Pending'
        )

    def test_admin_requires_login(self):

        response = self.client.get(
            reverse('admin:website_consultation_changelist')
        )

        self.assertEqual(response.status_code, 302)