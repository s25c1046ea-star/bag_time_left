# SPDX-FileCopyrightText: 2026 合志壮良
# SPDX-License-Identifier: MIT
import shutil

MIB = 1024 ** 2
GIB = 1024 ** 3


def seconds_left(free_bytes, rate_mib_s, reserve_gib):
    """Return the number of whole seconds that fit above the reserve."""
    if rate_mib_s <= 0 or reserve_gib < 0:
        raise ValueError('rate_mib_s must be positive and reserve_gib nonnegative')
    usable = max(0, free_bytes - reserve_gib * GIB)
    return usable // (rate_mib_s * MIB)


def measure(path, rate_mib_s, reserve_gib):
    return seconds_left(shutil.disk_usage(path).free, rate_mib_s, reserve_gib)
