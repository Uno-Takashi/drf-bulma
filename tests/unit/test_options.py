import pytest
from django.core.checks import run_checks

from drf_bulma import conf
from drf_bulma.templatetags import drf_bulma as tags


@pytest.fixture
def options(settings):
    def change(**values):
        settings.DRF_BULMA = values

    change()
    return change


def test_defaults(options):
    theme = tags.theme()
    assert theme["site_name"] == ""
    assert theme["home_url"] == "/"
    assert theme["scheme"] == "light dark"
    assert theme["logo"] == ""
    assert len(theme["stylesheets"]) == 1


def test_own_values(options):
    options(
        SITE_NAME="Shop",
        LOGO="shop/logo.svg",
        HOME_URL="/start/",
        COLOR_SCHEME="dark",
        STYLESHEETS=["shop/api.css", "https://example.com/a.css"],
    )
    theme = tags.theme()
    assert theme["site_name"] == "Shop"
    assert theme["logo"] == "/static/shop/logo.svg"
    assert theme["home_url"] == "/start/"
    assert theme["scheme"] == "dark"
    assert theme["stylesheets"][1:] == ["/static/shop/api.css", "https://example.com/a.css"]


def messages() -> list[str]:
    """What `manage.py check` says about the theme."""
    return [message.id for message in run_checks() if message.id.startswith("drf_bulma.")]


def test_checks_accept_the_defaults(options):
    options(**conf.DEFAULTS)
    assert messages() == []


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ({"SITENAME": "Shop"}, "drf_bulma.W001"),
        ({"COLOR_SCHEME": "black"}, "drf_bulma.E002"),
        ({"STYLESHEETS": "shop/api.css"}, "drf_bulma.E003"),
    ],
)
def test_checks_find_mistakes(options, values, expected):
    options(**values)
    assert messages() == [expected]


def test_checks_find_the_wrong_order(options, settings):
    others = [name for name in settings.INSTALLED_APPS if name != "drf_bulma"]
    settings.INSTALLED_APPS = [*others, "drf_bulma"]
    assert messages() == ["drf_bulma.E001"]
