import httpx

from tools import deploy_render


def test_render_api_uses_bearer_key_without_logging_it(monkeypatch, capsys):
    api_key = "test-render-key"
    captured = {}

    def fake_request(method, url, **kwargs):
        captured.update(method=method, url=url, **kwargs)
        return httpx.Response(200, json={"ok": True})

    monkeypatch.setattr(deploy_render.httpx, "request", fake_request)

    response = deploy_render._api("GET", "/owners", api_key)

    assert response == {"ok": True}
    assert captured["headers"]["Authorization"] == f"{deploy_render.AUTH_SCHEME} {api_key}"
    assert api_key not in capsys.readouterr().out
