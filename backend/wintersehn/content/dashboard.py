import random

from .footprint import footprint, privacy_section
from .models import SiteContent


def pick(items):
    return random.choice(items) if items else None


def news_section(key):
    sections = (
        item
        for group in SiteContent.objects.data("news", [])
        for item in group["items"]
    )
    return next((section for section in sections if section["key"] == key), {})


def section_items(key):
    return [
        item for group in news_section(key).get("groups", []) for item in group["items"]
    ]


def alternatives():
    return [item for item in section_items("apps") if item.get("replaces")]


def replaced():
    names = {service["name"] for item in alternatives() for service in item["replaces"]}
    return list(names)


def reduction():
    section = privacy_section(SiteContent.objects.data("news", []))
    return footprint(section)["reduction"] if section else None


def stat(label, value, unit=""):
    return {"label": label, "value": value, "unit": unit}


def count(singular, plural, items):
    return stat(singular if len(items) == 1 else plural, len(items))


def dashboard():
    return {
        "now": SiteContent.objects.data("now", []),
        "stats": [
            count("Medium", "Medien", section_items("news")),
            count("App", "Apps", section_items("apps")),
            count("ersetzter Dienst", "ersetzte Dienste", replaced()),
            stat("weniger Datenspur", reduction(), "%"),
        ],
        "alternative": pick(alternatives()),
        "medium": pick(section_items("news")),
    }
