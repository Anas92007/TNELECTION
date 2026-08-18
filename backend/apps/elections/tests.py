from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from .models import Election


class ElectionTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        Election.objects.create(year=2021, name='2021 Test Election')

    def test_election_model(self):
        e = Election.objects.get(year=2021)
        self.assertEqual(e.name, '2021 Test Election')

    def test_election_list_api(self):
        resp = self.client.get('/api/v1/elections/')
        self.assertEqual(resp.status_code, 200)
        self.assertTrue('results' in resp.data)
