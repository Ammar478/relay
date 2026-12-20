"""Suite-wide test environment.

Tests build throwaway git repositories (`git_run`, and one shell loop of 210
commits in test_progress_log.py). They inherit the machine's git config, and a
machine that signs every commit (`commit.gpgsign=true` with an external signing
program, as cloud sandboxes and many work laptops have) turns each of those
commits into a round trip to the signer. That made one test take ~30 s instead
of ~2 s, and under a full run it could wait on the signer indefinitely.

A test repository proves nothing by being signed, so signing is switched off
for every git process a test starts. `GIT_CONFIG_COUNT` adds config on top of
the user's own rather than replacing it, so identity and everything else still
comes from the environment each test sets up. `relay_model._git` scrubs every
`GIT_*` variable before it runs, so the code under test never sees these.
"""

import pytest

_NO_SIGNING = {
    "commit.gpgsign": "false",
    "tag.gpgsign": "false",
}


@pytest.fixture(autouse=True)
def _unsigned_test_commits(monkeypatch):
    monkeypatch.setenv("GIT_CONFIG_COUNT", str(len(_NO_SIGNING)))
    for index, (key, value) in enumerate(_NO_SIGNING.items()):
        monkeypatch.setenv(f"GIT_CONFIG_KEY_{index}", key)
        monkeypatch.setenv(f"GIT_CONFIG_VALUE_{index}", value)
