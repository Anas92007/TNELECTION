from django.test import TestCase
from rest_framework.test import APIClient
from .models import Constituency


class ConstituencyTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        Constituency.objects.create(constituency_number=1, name='Test', district='Chennai')

    def test_constituency_model(self):
        c = Constituency.objects.get(constituency_number=1)
        self.assertEqual(c.name, 'Test')

    def test_constituency_list_api(self):
        resp = self.client.get('/api/v1/constituencies/')
        self.assertEqual(resp.status_code, 200)
        self.assertTrue('results' in resp.data)
