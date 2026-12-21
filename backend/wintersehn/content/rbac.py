from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType

from .models import CRUD_KEYS, SiteContent

MANAGED_PERMISSIONS = [
    "view_admin",
    "view_monolith",
    "view_engineering",
    "view_article",
    "view_news",
    "change_sitecontent",
    *[
        f"{verb}_{key}"
        for key in CRUD_KEYS
        for verb in ("add", "view", "change", "delete")
    ],
    "add_permission",
    "change_permission",
    "delete_permission",
    "add_role",
    "change_role",
    "view_role",
    "delete_role",
    "change_user",
    "assign_user",
]


def managed_permissions_queryset():
    content_type = ContentType.objects.get_for_model(SiteContent)
    return Permission.objects.filter(
        content_type=content_type, codename__in=MANAGED_PERMISSIONS
    )


def set_role_permissions(group, codenames):
    valid_codenames = set(codenames) & set(MANAGED_PERMISSIONS)
    group.permissions.set(
        managed_permissions_queryset().filter(codename__in=valid_codenames)
    )


def user_permissions(user):
    return [
        codename
        for codename in MANAGED_PERMISSIONS
        if user.has_perm(f"content.{codename}")
    ]


def can_grant_permissions(user, codenames):
    valid_codenames = set(codenames) & set(MANAGED_PERMISSIONS)
    return valid_codenames <= set(user_permissions(user))


def permission_flags(user):
    return {
        "can_edit_content": user.has_perm("content.change_sitecontent"),
        **{
            f"can_{codename}": user.has_perm(f"content.{codename}")
            for codename in MANAGED_PERMISSIONS
        },
    }
