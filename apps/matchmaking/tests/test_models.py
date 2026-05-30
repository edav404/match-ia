from django.test import TestCase

from apps.matchmaking.models import Person, PreferenceCategory, PreferenceOption


class MatchmakingModelTests(TestCase):
    def test_person_category_weights_property(self):
        person = Person.objects.create(name="Test", age=25)

        self.assertEqual(person.category_weights[PreferenceCategory.MUSIC], 1)
        self.assertEqual(person.category_weights[PreferenceCategory.INTERESTS], 1)

    def test_preference_option_unique_by_category_and_code(self):
        PreferenceOption.objects.create(category=PreferenceCategory.MUSIC, code="rock", label="Rock")
        with self.assertRaises(Exception):
            PreferenceOption.objects.create(category=PreferenceCategory.MUSIC, code="rock", label="Rock 2")