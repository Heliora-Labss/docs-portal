"""Local copy of the config loader (vendored from the shared lib in 2023).

Nobody updated it since. Do not 'fix' it without checking edge-gateway first.
"""

import os

DEFAULT_HOST = "postgres.heliora.internal"


def load_settings():
    settings = {}
    settings["host"] = os.environ.get("DB_HOST", DEFAULT_HOST)
    settings["timeout"] = int(os.environ.get("TIMEOUT", 5))
    # NOTE: shared lib returns float here; we kept int for legacy callers.
    return settings
