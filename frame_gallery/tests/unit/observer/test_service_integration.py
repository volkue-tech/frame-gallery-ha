"""Regular entry/store/publisher wiring with synthetic I/O, never HA or TV access."""

from __future__ import annotations

import json
import signal
from ipaddress import IPv4Network, ip_address
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from tests.support.clock import FakeClock
from tests.support.net import FakeResolver, FakeTransport
from tests.unit.ha.test_current_artwork import response
from tests.unit.observer.test_backend import DEVICE, HOST, Rig

from frame_gallery import __main__ as entry
from frame_gallery.budget.deadline import Deadline
from frame_gallery.ha.current_artwork import OWNER_KEY, PATH
from frame_gallery.isolation.process import Launch
from frame_gallery.observer.model import Action, Command
from frame_gallery.store.artwork_bindings import BindingStore
from frame_gallery.store.delivery_associations import DeliveryAssociation, DeliveryAssociations
from frame_gallery.store.layout import StoreLayout
from frame_gallery.store.observer_targets import TargetStore


@pytest.mark.parametrize("refresh", [False, True])
@pytest.mark.parametrize(
    ("fail_at", "failure_kind"),
    [(0, 500), (1, 500), (1, 401), (1, 403), (1, "collision"), (2, 500), (2, "collision")],
)
def test_regular_entry_keeps_send_and_retired_sensor_separate(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fail_at: int,
    failure_kind: int | str,
    refresh: bool,
) -> None:
    host, clock = Rig(tmp_path), FakeClock()
    scratch = tmp_path / "tmp"
    scratch.mkdir()
    paths = StoreLayout(data=host.data, media=host.media, tmp=scratch)
    (host.data / "options.json").write_text(
        json.dumps(
            {
                "tv_host": str(HOST),
                "background_mode": True,
                "current_state_refresh": refresh,
                "standby_resume": True,
                "confirm_current_artwork": True,
                "resume_state_entity": "remote.frame",
            }
        )
    )
    sentinel = host.data / "state" / "user-sentinel.txt"
    sentinel.write_bytes(b"preserve unrelated user state")
    TargetStore(host.data).pin(HOST, DEVICE)
    store = BindingStore(host.data)
    owner = store.owner()
    transport = FakeTransport(clock=clock)
    for index in range(1, 25):
        if index == fail_at:
            if failure_kind == "collision":
                transport.add(response({"attributes": {OWNER_KEY: "different-owner"}}))
            else:
                assert isinstance(failure_kind, int)
                transport.add(response({}, failure_kind))
            break
        transport.add(response({"attributes": {OWNER_KEY: owner}}), response({}))
    resolver = FakeResolver({"supervisor": (ip_address("172.30.32.2"),)})
    monkeypatch.setattr(entry, "_system_network", lambda: (resolver, transport))
    monkeypatch.setattr(
        entry,
        "ContainerNetworks",
        lambda: SimpleNamespace(
            container_networks=lambda: (IPv4Network("172.30.32.0/23"),),
        ),
    )
    monkeypatch.setattr(entry, "StoreLayout", lambda: paths)
    monkeypatch.setattr(entry, "SystemClock", lambda: clock)
    monkeypatch.setattr(entry, "configure_logging", lambda **_kw: None)
    monkeypatch.setattr(
        entry,
        "os",
        SimpleNamespace(
            environ={
                "PATH": "/usr/bin",
                "SUPERVISOR_TOKEN": "synthetic-service-token",
            }
        ),
    )
    monkeypatch.setattr(
        entry,
        "sys",
        SimpleNamespace(
            platform="darwin",
            stdin=SimpleNamespace(fileno=lambda: 123),
            stderr=None,
        ),
    )
    monkeypatch.setattr(Launch, "production", lambda: SimpleNamespace(enforced=True))
    monkeypatch.setattr(
        entry,
        "signal",
        SimpleNamespace(
            SIGTERM=signal.SIGTERM,
            signal=lambda *_a: signal.SIG_DFL,
        ),
    )

    def forbidden(*args: object, **kwargs: object) -> None:
        pytest.fail("the idle service must never construct TV or wake workers")

    for name in ("ProcessExecutor", "SessionProcess", "SupervisorHelperReader", "HostObserver"):
        monkeypatch.setattr(entry, name, forbidden, raising=False)

    sent: list[bool] = []

    def child(_environ: object, _stopping: Any) -> object:
        def send() -> int:
            sent.append(True)
            host.record["delivered_at"] = clock.utc_now().isoformat()
            host.record["tv_device_id"] = DEVICE
            DeliveryAssociations(host.data).remember(
                DeliveryAssociation.from_record(host.record),
                Deadline.after(clock, 5, "save receipt"),
            )
            host.save()
            return 0

        return SimpleNamespace(run=send)

    monkeypatch.setattr(entry, "DeliveryProcess", child)
    frozen: dict[str, bytes] = {}
    incoming = SimpleNamespace(closed=False)
    step = 0

    def receive(_timeout: float) -> Command | None:
        nonlocal step
        step += 1
        clock.advance(1)
        if step in {1, 10}:
            return Command(
                Action.REFRESH_CURRENT, f"refresh_{step:03d}", clock.utc_now().timestamp()
            )
        if step == 2:
            return Command(Action.NEW_ARTWORK, "request_001", clock.utc_now().timestamp())
        if step == 3:
            for name in ("current.json", "artwork-bindings.json"):
                file = host.data / "state" / name
                if file.exists():
                    frozen[name] = file.read_bytes()
            return Command(Action.NEW_ARTWORK, "request_001", clock.utc_now().timestamp())
        if step == 4:
            clock.advance(3600 * 8)
            return Command(Action.NEW_ARTWORK, "request_old", clock.utc_now().timestamp() - 3600)
        if step >= 11:
            incoming.closed = True
        assert step <= 11
        return None

    incoming.receive = receive
    monkeypatch.setattr(entry, "ServiceInput", lambda _fd: incoming)
    assert entry.background_main() == (70 if fail_at else 0)
    posts = [
        json.loads(call.request.body or b"{}")
        for call in transport.calls
        if call.request.method == "POST"
    ]
    assert all(call.request.target == PATH for call in transport.calls)
    assert all(call.request.method in {"GET", "POST"} for call in transport.calls)
    assert len(sent) == int(fail_at != 1)
    assert len(transport.calls) == ((fail_at - 1) * 2 + 1 if fail_at else 4)
    for post in posts:
        assert post["state"] == "paused"
        attrs = post["attributes"]
        assert attrs["background_mode"]
        assert not attrs["preview_available"]
        assert {"title", "artist", "tv_content_id", "work_id"}.isdisjoint(attrs)
    for name, data in frozen.items():
        assert (host.data / "state" / name).read_bytes() == data
    assert sentinel.read_bytes() == b"preserve unrelated user state"
    if sent:
        assert DeliveryAssociations(host.data).find(DEVICE, "MY_TEST") is not None
    assert not host.executor.calls
