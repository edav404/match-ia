from django.urls import reverse
from rest_framework.test import APITestCase


class PersonViewSetTests(APITestCase):
    def test_create_person_endpoint(self):
        response = self.client.post(
            reverse("person-list"),
            {
                "name": "Carla",
                "age": 26,
                "city": "Medellín",
                "preferences": {
                    "music": ["jazz"],
                    "pets": ["perros"],
                },
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["name"], "Carla")
        self.assertIn("music", response.data["preferences"])