"""
Local SMTP debug server — prints all received emails to stdout.
Useful on Windows where Python's built-in smtpd module is deprecated.

Usage (Windows PowerShell or CMD):
    python smtp_server.py

The server listens on localhost:1025.
Point any mail client or script at smtp://localhost:1025 (no auth required).
"""

import asyncio
from aiosmtpd.controller import Controller
from aiosmtpd.handlers import Debugging


def main() -> None:
    handler = Debugging()
    controller = Controller(handler, hostname="127.0.0.1", port=1025)
    controller.start()
    print("SMTP debug server running on localhost:1025 — press Ctrl+C to stop.")
    try:
        asyncio.get_event_loop().run_forever()
    except KeyboardInterrupt:
        pass
    finally:
        controller.stop()


if __name__ == "__main__":
    main()
