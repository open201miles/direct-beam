"""Direct, bounded peer message envelopes over an existing SFTP route."""

from .core import InboxStore, Message, build_message, load_config

__all__ = ["InboxStore", "Message", "build_message", "load_config"]
__version__ = "0.1.1"
