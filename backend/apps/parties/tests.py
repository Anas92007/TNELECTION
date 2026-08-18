from django.test import TestCase
from rest_framework.test import APIClient
from .models import Party


class PartyTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        Party.objects.create(name='Test Party', party_code='TP')

    def test_party_model(self):
        p = Party.objects.get(party_code='TP')
        self.assertEqual(p.name, 'Test Party')

    def test_party_list_api(self):
        resp = self.client.get('/api/v1/parties/')
        self.assertEqual(resp.status_code, 200)
        self.assertTrue('results' in resp.data)
