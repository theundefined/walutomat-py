# SPDX-FileCopyrightText: 2025-present Your Name <your@email.com>
#
# SPDX-License-Identifier: MIT
"""
A Python library for the Walutomat.pl API
"""

__version__ = "0.0.20261228.1619"

from .client import WalutomatAPIError, WalutomatClient

__all__ = ["WalutomatClient", "WalutomatAPIError"]
