from django.test import TestCase
from django.urls import reverse
from .models import Products


class ProductIntegrationTestCase(TestCase):

    def test_create_cheap_product(self):
        # Test that a cheap product (price < 100) is NOT saved

        response = self.client.post(
            reverse("home"),
            {"name": "Cheap Product", "price": "50"}  # price as string
        )

        # Check redirect happened
        self.assertEqual(response.status_code, 302)

        # Product should NOT exist in database
        with self.assertRaises(Products.DoesNotExist):
            Products.objects.get(name="Cheap Product")
