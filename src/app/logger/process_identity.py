"""Process identity stamped on every log record of one process."""

import socket
from dataclasses import dataclass, field

from app.config import Environment
from app.distribution import installed_app_version


@dataclass(frozen=True, slots=True)
class ProcessIdentity:
    """Fields written on every record and protected from call-site kwargs.

    ``app_version`` and ``instance`` are filled when the caller omits them.
    A test passes either one to keep the record independent of the machine
    and of the installed distribution. ``LogManager`` only copies these values;
    it does not look up the host name or the installed version itself.

    Attributes:
        env: Deployment environment. The manager stamps ``env.value``.
        app_name: Log ``app`` identity. Production passes ``APP_NAME``.
        instance: Host name. Defaults to ``socket.gethostname()``.
        app_version: Installed distribution version. Defaults to
            ``installed_app_version()``.
    """

    env: Environment
    app_name: str
    instance: str = field(default_factory=socket.gethostname)
    app_version: str = field(default_factory=installed_app_version)
