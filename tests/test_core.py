from mytool.core import run

def test_run_smoke(monkeypatch):
    # make flaky_operation_deterministic by faking random to be high
    import random
    monkeypatch.setattr(random, "random", lambda: 0.99)
    assert run("Abbas") == "success"