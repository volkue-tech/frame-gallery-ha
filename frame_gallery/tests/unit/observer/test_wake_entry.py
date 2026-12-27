"""D-255 regression: nothing can arm the legacy service by waking the TV."""

from pathlib import Path

import pytest

from frame_gallery.observer.model import Action, Command, Observation, Status
from frame_gallery.observer.service import ScriptSender
from frame_gallery.store.artwork_bindings import BindingStore


@pytest.mark.parametrize("stop_during_claim", [True, False])
def test_script_replay_and_shutdown_race(tmp_path: Path, stop_during_claim: bool) -> None:
    store = BindingStore(tmp_path)
    sent: list[int] = []
    paused: list[Observation] = []
    command = Command(Action.NEW_ARTWORK, "request_123", 1000)
    stopped = False

    def claim(request: Command) -> bool:
        nonlocal stopped
        stopped = stop_during_claim
        return store.claim(request, 1000)

    def send() -> int:
        sent.append(1)
        return 0

    def is_stopped() -> bool:
        return stopped

    for _ in range(2):
        stopped = False
        sender = ScriptSender(send=send, publish=paused.append, claim=claim, stopped=is_stopped)
        sender.start()
        for _tick in range(57600):
            sender.tick()
        assert not sender.command(Command(Action.REFRESH_CURRENT, "refresh_123", 1000))
        sender.command(command)
        sender.stop()
    assert sent == ([] if stop_during_claim else [1])
    assert len(paused) == 4
    assert all(item.status == Status.PAUSED and item.content_id is None for item in paused)
