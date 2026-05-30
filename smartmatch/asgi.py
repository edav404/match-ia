"""ASGI config for SmartMatch."""

import os

from django.core.asgi import get_asgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "smartmatch.settings")

application = get_asgi_application()