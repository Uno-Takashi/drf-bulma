from django.apps import AppConfig


class DRFBulmaConfig(AppConfig):
    name = "drf_bulma"
    verbose_name = "REST framework in Bulma"

    def ready(self) -> None:
        from . import checks  # noqa: F401
