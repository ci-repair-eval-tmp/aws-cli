import platform

import pytest


class _ConditionalSkip:
    """A skip condition that supports both decorator usage styles.

    It can be applied directly, e.g. ``@skip_if_windows``, or called with
    a reason to create the marker, e.g. ``@skip_if_windows("reason")``.
    The reason is optional so both styles remain valid.
    """

    def __init__(self, condition, default_reason):
        self._condition = condition
        self._default_reason = default_reason

    def __call__(self, reason_or_test=None):
        # When used directly as a decorator, the decorated object is passed
        # in as the only argument. In that case, apply the marker to it.
        if callable(reason_or_test):
            return pytest.mark.skipif(
                self._condition, reason=self._default_reason
            )(reason_or_test)
        reason = (
            self._default_reason
            if reason_or_test is None
            else reason_or_test
        )
        return pytest.mark.skipif(self._condition, reason=reason)


_IS_POSIX = platform.system() in ['Darwin', 'Linux']

skip_if_windows = _ConditionalSkip(
    not _IS_POSIX,
    "This test does not run on windows.",
)
if_windows = _ConditionalSkip(
    _IS_POSIX,
    "This test only runs on windows.",
)
