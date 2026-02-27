"""
ASGI config for evaluacion_virtual project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'evaluacion_virtual.settings')

application = get_asgi_application()
