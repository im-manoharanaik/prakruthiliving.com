import os
import sys

# Project directory
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

# Add project directory to Python path
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

# Activate virtual environment
VENV_PATH = os.path.join(PROJECT_DIR, "venv")
activate_this = os.path.join(VENV_PATH, "bin", "activate_this.py")

if os.path.exists(activate_this):
    with open(activate_this) as file:
        exec(file.read(), {"__file__": activate_this})

# Django settings
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()