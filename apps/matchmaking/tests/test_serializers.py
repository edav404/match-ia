from django.test import TestCase

from apps.matchmaking.api.serializers import PersonSerializer


class PersonSerializerTests(TestCase):
    def test_serializer_creates_nested_preferences(self):
        payload = {
            "name": "Ana",
            "age": 28,
            "city": "Bogotá",
            "music_weight": 4,
            "sports_weight": 2,
            "personality_weight": 5,
            "pets_weight": 3,
            "hobbies_weight": 4,
            "interests_weight": 5,
            "preferences": {
                "music": ["rock", "indie"],
                "sports": ["fútbol"],
                "hobbies": ["lectura"],
            },
        }

        serializer = PersonSerializer(data=payload)
        self.assertTrue(serializer.is_valid(), serializer.errors)
        person = serializer.save()

        self.assertEqual(person.name, "Ana")
        self.assertEqual(person.preference_links.count(), 4)
        self.assertEqual(person.preferences.count(), 4)

    def test_serializer_represents_preferences_grouped_by_category(self):
        payload = {
            "name": "Luis",
            "age": 31,
            "preferences": {
                "interests": ["tecnología"],
            },
        }
        serializer = PersonSerializer(data=payload)
        self.assertTrue(serializer.is_valid(), serializer.errors)
        person = serializer.save()

        representation = PersonSerializer(person).data
        self.assertIn("interests", representation["preferences"])