"""WSGI entry point. Configuration comes only from the environment; incomplete configuration fails at start."""
import logging

from app import create_app

# Operational entry point: emit INFO access logs to stderr. Without this the root logger stays at WARNING
# and the sanitized access log is silently dropped in the container.
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(name)s:%(message)s")

application = create_app()
