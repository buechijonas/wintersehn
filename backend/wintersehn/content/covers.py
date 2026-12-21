import re
from urllib.parse import urlparse

from django.core.files.base import ContentFile
from rest_framework.exceptions import ValidationError

from commons.http import fetch

LIMIT = 8
TIMEOUT = 5
MAX_REDIRECTS = 3
HOSTS = {
    "covers.openlibrary.org",
    "archive.org",
    "mzstatic.com",
    "wikimedia.org",
}
OPEN_LIBRARY = "https://openlibrary.org/search.json"
OPEN_LIBRARY_COVER = "https://covers.openlibrary.org/b/id/{}-L.jpg"
ITUNES = "https://itunes.apple.com/search"
WIKIPEDIA = "https://en.wikipedia.org/w/api.php"
WIKIDATA = "https://www.wikidata.org/w/api.php"
PUBLISHER = "P123"
DIRECTOR_PROPS = ["P57", "P170", "P449"]
INSTANCE_OF = "P31"
PERSON_KINDS = {"Q5"}
FILM_KINDS = {"Q11424", "Q5398426"}
GAME_KINDS = {"Q7889"}
TITLE_SUFFIX = re.compile(r" \([^)]*\)$")


def suggestion(name, subtitle, cover):
    return {"name": name, "subtitle": subtitle, "cover": cover}


def get_json(url, **params):
    return fetch("get", url, timeout=TIMEOUT, params=params).json()


def books(query):
    hits = get_json(
        OPEN_LIBRARY,
        q=query,
        limit=LIMIT * 2,
        fields="title,author_name,cover_i",
    )["docs"]
    return [
        suggestion(
            hit["title"],
            (hit.get("author_name") or [""])[0],
            OPEN_LIBRARY_COVER.format(hit["cover_i"]),
        )
        for hit in hits
        if hit.get("cover_i")
    ]


def itunes(query, **params):
    return get_json(ITUNES, term=query, limit=LIMIT, **params)["results"]


def podcasts(query):
    return [
        suggestion(hit["collectionName"], hit["artistName"], hit["artworkUrl600"])
        for hit in itunes(query, media="podcast")
        if hit.get("artworkUrl600")
    ]


def wikipedia(query):
    pages = get_json(
        WIKIPEDIA,
        action="query",
        format="json",
        formatversion=2,
        generator="search",
        gsrsearch=query,
        gsrlimit=LIMIT * 2,
        prop="pageimages|description|pageprops",
        ppprop="wikibase_item",
        piprop="thumbnail",
        pithumbsize=600,
        pilicense="any",
    )
    return sorted(
        pages.get("query", {}).get("pages", []), key=lambda page: page["index"]
    )


def wikidata(ids, **params):
    return get_json(
        WIKIDATA, action="wbgetentities", format="json", ids="|".join(ids), **params
    )["entities"]


def claimed(entity, prop):
    return [
        claim["mainsnak"]["datavalue"]["value"]["id"]
        for claim in entity["claims"].get(prop, [])
        if "datavalue" in claim["mainsnak"]
    ]


def credit(entity, props):
    return next((owner for prop in props for owner in claimed(entity, prop)), "")


def labels(ids):
    if not ids:
        return {}
    entities = wikidata(ids, props="labels", languages="en", languagefallback=1)
    return {
        item: entity["labels"]["en"]["value"]
        for item, entity in entities.items()
        if "en" in entity["labels"]
    }


def wikibase_item(page):
    return page.get("pageprops", {}).get("wikibase_item", "")


def credited(query, kinds, props=()):
    pages = [
        page
        for page in wikipedia(query)
        if page.get("thumbnail") and wikibase_item(page)
    ]
    entities = wikidata(map(wikibase_item, pages), props="claims") if pages else {}
    pages = [
        page
        for page in pages
        if kinds & set(claimed(entities[wikibase_item(page)], INSTANCE_OF))
    ][:LIMIT]
    owners = {
        wikibase_item(page): credit(entities[wikibase_item(page)], props)
        for page in pages
    }
    names = labels(set(owners.values()) - {""})
    return [
        suggestion(
            TITLE_SUFFIX.sub("", page["title"]),
            names.get(owners[wikibase_item(page)], ""),
            page["thumbnail"]["source"],
        )
        for page in pages
    ]


def films(query):
    return credited(query, FILM_KINDS, DIRECTOR_PROPS)


def games(query):
    return credited(f"{query} video game", GAME_KINDS, [PUBLISHER])


def people(query):
    return credited(query, PERSON_KINDS)


SOURCES = {
    "books": books,
    "podcasts": podcasts,
    "films": films,
    "games": games,
    "people": people,
}


def search(section, q):
    return SOURCES[section](q)[:LIMIT]


def is_allowed(url):
    parts = urlparse(url)
    host = parts.hostname or ""
    return parts.scheme == "https" and any(
        host == allowed or host.endswith(f".{allowed}") for allowed in HOSTS
    )


def download(url, redirects=MAX_REDIRECTS):
    if not is_allowed(url) or redirects < 0:
        raise ValidationError({"detail": "Diese Bildquelle ist nicht erlaubt."})
    response = fetch("get", url, timeout=TIMEOUT, allow_redirects=False)
    if response.is_redirect:
        return download(response.headers["Location"], redirects - 1)
    if not response.headers.get("Content-Type", "").startswith("image/"):
        raise ValidationError({"detail": "Datei ist kein gültiges Bild."})
    return ContentFile(response.content)
