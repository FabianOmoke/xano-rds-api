import requests
from data import xano_client
from data import local_db


def test_get_artist_propagates_timeout(monkeypatch):
    # make requests.get raise a timeout
    def raise_timeout(*args, **kwargs):
        raise requests.exceptions.ReadTimeout("timeout")

    monkeypatch.setattr(requests, "get", raise_timeout)

    existing_id = list(local_db._artists.keys())[0]
    try:
        xano_client.get_artist(existing_id)
        assert False, "expected ReadTimeout to be raised"
    except requests.exceptions.ReadTimeout:
        pass


def test_create_update_delete_propagate_errors(monkeypatch):
    def raise_post(*args, **kwargs):
        raise requests.exceptions.RequestException("post fail")

    monkeypatch.setattr(requests, "post", raise_post)
    try:
        xano_client.create_artist({"name": "fallback-create"})
        assert False, "expected RequestException"
    except requests.exceptions.RequestException:
        pass

    # PUT error
    def raise_put(*args, **kwargs):
        raise requests.exceptions.RequestException("put fail")

    monkeypatch.setattr(requests, "put", raise_put)
    try:
        xano_client.update_artist("some-id", {"name": "fallback-updated"})
        assert False, "expected RequestException"
    except requests.exceptions.RequestException:
        pass

    # DELETE error
    def raise_delete(*args, **kwargs):
        raise requests.exceptions.RequestException("delete fail")

    monkeypatch.setattr(requests, "delete", raise_delete)
    try:
        xano_client.delete_artist("some-id")
        assert False, "expected RequestException"
    except requests.exceptions.RequestException:
        pass
