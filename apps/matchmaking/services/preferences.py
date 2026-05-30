from collections import defaultdict

from django.utils.text import slugify

from apps.matchmaking.models import Person, PersonPreference, PreferenceCategory, PreferenceOption


CATEGORY_WEIGHT_FIELD_MAP = {
    PreferenceCategory.MUSIC: "music_weight",
    PreferenceCategory.SPORTS: "sports_weight",
    PreferenceCategory.PERSONALITY: "personality_weight",
    PreferenceCategory.PETS: "pets_weight",
    PreferenceCategory.HOBBIES: "hobbies_weight",
    PreferenceCategory.INTERESTS: "interests_weight",
}


def normalize_text(value: str) -> str:
    return " ".join(str(value).strip().split())


def normalize_code(value: str) -> str:
    return slugify(normalize_text(value))


def group_person_preferences(person: Person) -> dict[str, list[dict[str, object]]]:
    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    links = person.preference_links.select_related("option").order_by("option__category", "priority", "option__label")
    for link in links:
        grouped[link.option.category].append(
            {
                "id": link.option_id,
                "code": link.option.code,
                "label": link.option.label,
                "priority": link.priority,
            }
        )
    return dict(grouped)


def sync_person_preferences(person: Person, preferences_payload: dict[str, list[dict[str, object]]]) -> None:
    PersonPreference.objects.filter(person=person).delete()

    if not preferences_payload:
        return

    links: list[PersonPreference] = []
    for category, options in preferences_payload.items():
        for option_payload in options:
            code = option_payload["code"]
            label = option_payload["label"]
            priority = option_payload["priority"]
            option, created = PreferenceOption.objects.get_or_create(
                category=category,
                code=code,
                defaults={"label": label},
            )
            if not created and option.label != label:
                option.label = label
                option.save(update_fields=["label"])
            links.append(PersonPreference(person=person, option=option, priority=priority))

    PersonPreference.objects.bulk_create(links)