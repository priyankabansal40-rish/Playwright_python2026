import os
import sys
import pytest

# Prevent Python from writing .pyc files and __pycache__ when possible.
# Note: This must be set before the Python interpreter imports modules to
# fully prevent cache file creation. For CI/local runs, prefer exporting
# PYTHONDONTWRITEBYTECODE=1 in your shell or running `python -B -m pytest`.
os.environ.setdefault('PYTHONDONTWRITEBYTECODE', '1')

# Ensure project root is on sys.path so tests can import package modules
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


@pytest.fixture()
def navigateToAmazon(page):
    page.goto("https://www.amazon.com/")