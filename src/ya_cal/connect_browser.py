from .browser_pairing import Pairing
from .plugin_catalog import catalog
from .wizard import connect


def apply(db, context, fields):
    connect(fields["email"], fields["password"], fields["mode"], fields["tz"])


session = Pairing(catalog, apply)


def begin_plugin_connection() -> dict:
    """Open the personal CalDAV connection form."""
    return session.begin()
