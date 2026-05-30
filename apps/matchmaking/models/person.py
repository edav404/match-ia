from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Person(models.Model):
    name = models.CharField(max_length=120)
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18), MaxValueValidator(99)])
    gender = models.CharField(max_length=40, blank=True)
    city = models.CharField(max_length=120, blank=True)
    biography = models.TextField(blank=True)

    music_weight = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(0), MaxValueValidator(10)])
    sports_weight = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(0), MaxValueValidator(10)])
    personality_weight = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(0), MaxValueValidator(10)])
    pets_weight = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(0), MaxValueValidator(10)])
    hobbies_weight = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(0), MaxValueValidator(10)])
    interests_weight = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(0), MaxValueValidator(10)])

    preferences = models.ManyToManyField(
        "PreferenceOption",
        through="PersonPreference",
        related_name="persons",
        blank=True,
    )

    class Meta:
        ordering = ("name", "id")

    def __str__(self) -> str:
        return f"{self.name} ({self.age})"

    @property
    def category_weights(self) -> dict[str, int]:
        return {
            "music": self.music_weight,
            "sports": self.sports_weight,
            "personality": self.personality_weight,
            "pets": self.pets_weight,
            "hobbies": self.hobbies_weight,
            "interests": self.interests_weight,
        }