from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class PreferenceCategory(models.TextChoices):
    MUSIC = "music", "Música"
    SPORTS = "sports", "Deportes"
    PETS = "pets", "Mascotas"
    PERSONALITY = "personality", "Personalidad"
    HOBBIES = "hobbies", "Hobbies"
    INTERESTS = "interests", "Intereses"


class PreferenceOption(models.Model):
    category = models.CharField(max_length=32, choices=PreferenceCategory.choices, db_index=True)
    code = models.SlugField(max_length=80)
    label = models.CharField(max_length=120)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("category", "label")
        constraints = [
            models.UniqueConstraint(fields=("category", "code"), name="uq_preference_option_category_code"),
        ]

    def __str__(self) -> str:
        return f"{self.label} ({self.category})"


class PersonPreference(models.Model):
    person = models.ForeignKey("Person", on_delete=models.CASCADE, related_name="preference_links")
    option = models.ForeignKey(PreferenceOption, on_delete=models.CASCADE, related_name="person_links")
    priority = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(10)])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("person_id", "option__category", "priority", "option__label")
        constraints = [
            models.UniqueConstraint(fields=("person", "option"), name="uq_person_preference_option"),
        ]

    def __str__(self) -> str:
        return f"{self.person_id}:{self.option_id}"