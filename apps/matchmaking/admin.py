from django.contrib import admin

from apps.matchmaking.models import Person, PersonPreference, PreferenceOption


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ("name", "age", "gender", "city")
    search_fields = ("name", "city", "gender")
    list_filter = ("gender", "city")


@admin.register(PreferenceOption)
class PreferenceOptionAdmin(admin.ModelAdmin):
    list_display = ("label", "category", "code", "is_active")
    search_fields = ("label", "code")
    list_filter = ("category", "is_active")


@admin.register(PersonPreference)
class PersonPreferenceAdmin(admin.ModelAdmin):
    list_display = ("person", "option", "priority")
    search_fields = ("person__name", "option__label", "option__code")
    list_filter = ("option__category",)