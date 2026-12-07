# this file is @generated
from __future__ import annotations

import typing as t

EventPropertyValue: t.TypeAlias = str | float | bool
"""A property's value: a string, a number or a boolean. Metering keeps every value as text: a
number as written (`1048576`, `0.25`; send a string to keep a value past 2^64 or 17
significant digits exact), a boolean as `true` or `false`. `null`, an object or an array is
refused."""
