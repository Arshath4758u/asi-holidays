OWNER_GROUP = "Owner"


def can_see_all(user):
    """Owners (superusers or members of the 'Owner' group) see every record."""
    return user.is_superuser or user.groups.filter(name=OWNER_GROUP).exists()


def scoped(qs, user, lookup="assigned_to"):
    """Staff see only records assigned to them. Owners see everything."""
    if can_see_all(user):
        return qs
    return qs.filter(**{lookup: user})
