from django.db import migrations

LITERATURE = [
    {"key": "books", "title": "Bücher", "subtitle": "Autor", "items": []},
    {"key": "podcasts", "title": "Podcasts", "subtitle": "Kanal", "items": []},
    {"key": "films", "title": "Filme / Serien", "subtitle": "Regisseur", "items": []},
    {"key": "games", "title": "Spiele", "subtitle": "Publisher", "items": []},
    {"key": "people", "title": "Personen", "subtitle": None, "items": []},
]


def seed(apps, schema_editor):
    SiteContent = apps.get_model("content", "SiteContent")
    SiteContent.objects.get_or_create(key="literature", defaults={"data": LITERATURE})


def unseed(apps, schema_editor):
    SiteContent = apps.get_model("content", "SiteContent")
    SiteContent.objects.filter(key="literature").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0029_view_news_literature_permissions"),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
