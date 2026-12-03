from django.test import TestCase
from django.urls import reverse
from .models import Dealer
class DealerApiTests(TestCase):
    def test_dealers_endpoint(self):
        Dealer.objects.create(name="Test Motors", city="Wichita", state="Kansas")
        response = self.client.get("/api/dealers/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]["name"], "Test Motors")
