from rest_framework import serializers

from apps.matchmaking.models import Person, PreferenceCategory
from apps.matchmaking.services.preferences import (
    group_person_preferences,
    normalize_code,
    normalize_text,
    sync_person_preferences,
)


class PreferencesField(serializers.Field):
    default_error_messages = {
        "type": "preferences must be an object keyed by category.",
        "category": "Unsupported preference category: {category}.",
        "items": "Preference values for category '{category}' must be a list.",
        "item_type": "Each preference entry must be a string or an object.",
        "empty": "Preference entries cannot be empty.",
    }

    def to_representation(self, value):
        person = self.parent.instance
        if person is None:
            return {}
        return group_person_preferences(person)

    def to_internal_value(self, data):
        if data in (None, ""):
            return {}
        if not isinstance(data, dict):
            self.fail("type")

        allowed_categories = set(PreferenceCategory.values)
        normalized: dict[str, list[dict[str, object]]] = {}

        for category, items in data.items():
            if category not in allowed_categories:
                self.fail("category", category=category)
            if items is None:
                items = []
            if not isinstance(items, list):
                self.fail("items", category=category)

            seen_codes: set[str] = set()
            normalized_items: list[dict[str, object]] = []
            for position, item in enumerate(items, start=1):
                if isinstance(item, str):
                    label = normalize_text(item)
                    code = normalize_code(label)
                    priority = position
                elif isinstance(item, dict):
                    raw_label = item.get("label") or item.get("value") or item.get("code")
                    label = normalize_text(raw_label) if raw_label else ""
                    code = normalize_code(item.get("code") or label)
                    priority = int(item.get("priority", position))
                else:
                    self.fail("item_type")

                if not label or not code:
                    self.fail("empty")

                if code in seen_codes:
                    continue
                seen_codes.add(code)

                normalized_items.append({"code": code, "label": label, "priority": priority})

            normalized[category] = normalized_items

        return normalized


class PersonSerializer(serializers.ModelSerializer):
    preferences = PreferencesField(required=False)

    class Meta:
        model = Person
        fields = [
            "id",
            "name",
            "age",
            "gender",
            "city",
            "biography",
            "music_weight",
            "sports_weight",
            "personality_weight",
            "pets_weight",
            "hobbies_weight",
            "interests_weight",
            "preferences",
        ]
        read_only_fields = ["id"]

    def create(self, validated_data):
        preferences_data = validated_data.pop("preferences", {})
        person = Person.objects.create(**validated_data)
        sync_person_preferences(person, preferences_data)
        return person

    def update(self, instance, validated_data):
        preferences_data = validated_data.pop("preferences", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if preferences_data is not None:
            sync_person_preferences(instance, preferences_data)

        return instance