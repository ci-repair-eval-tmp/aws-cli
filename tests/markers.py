import platform

import pytest


class _PlatformMarker:
    def __init__(self, condition, default_reason):
        self._condition = condition
        self._default_reason = default_reason

    def __call__(self, target=None, reason=None):
        if reason is None and target is not None and not callable(target):
            reason = target
        if callable(target):
            return self._make_marker(self._default_reason)(target)
        return self._make_marker(reason or self._default_reason)

    def _make_marker(self, reason):
        return pytest.mark.skipif(self._condition, reason=reason)


skip_if_windows = _PlatformMarker(
    platform.system() not in ['Darwin', 'Linux'],
    "This test does not run on windows.",
)
if_windows = _PlatformMarker(
    platform.system() in ['Darwin', 'Linux'],
    "This test only runs on windows.",
)
