"""Backwards-compatibility shim for the pre-0.2.0 package name.

The SDK was renamed: PyPI package ``at-utility-sdk`` → ``metrecept-sdk``,
import module ``at_utility_sdk`` → ``metrecept_sdk``. Existing installs keep
working through this shim; migrate imports when convenient.
"""

from __future__ import annotations

import warnings as _warnings

_warnings.warn(
    "at_utility_sdk is deprecated; install 'metrecept-sdk' and import "
    "'metrecept_sdk' instead.",
    DeprecationWarning,
    stacklevel=2,
)

from metrecept_sdk import *  # noqa: F401,F403,E402
from metrecept_sdk import (  # noqa: F401,E402
    DEFAULT_BASE_URL,
    LOCAL_BASE_URL,
    openai_client,
)
