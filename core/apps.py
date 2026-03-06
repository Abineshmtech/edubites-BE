from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = 'core'

    def ready(self):
        # Import signal handlers
        import core.signals  # noqa: F401
