from typing import Dict, List, Optional
import logging
import requests
from requests import RequestException, ReadTimeout

from config import XANO_BASE_URL


LOG = logging.getLogger(__name__)


BASE = XANO_BASE_URL.rstrip("/")


def _url(path: str) -> str:
    return f"{BASE}/{path.lstrip('/') }"


def get_all_artists() -> List[Dict]:
    resp = requests.get(_url("artists"), timeout=5)
    resp.raise_for_status()
    data = resp.json()
    # Filter to the fields we expect in our DB/schema
    return [_filter_artist(a) for a in data]


def get_artist(artist_id: str) -> Optional[Dict]:
    resp = requests.get(_url(f"artists/{artist_id}"), timeout=5)
    if resp.status_code == 404:
        return None
    resp.raise_for_status()
    return _filter_artist(resp.json())


def create_artist(data: Dict) -> Dict:
    resp = requests.post(_url("artists"), json=data, timeout=5)
    resp.raise_for_status()
    return resp.json()


def update_artist(artist_id: str, data: Dict) -> Optional[Dict]:
    resp = requests.put(_url(f"artists/{artist_id}"), json=data, timeout=5)
    if resp.status_code == 404:
        return None
    resp.raise_for_status()
    return resp.json()


# Fields/schema we expect from Xano for an artist record
ARTIST_FIELDS = [
    "id",
    "created_at",
    "name",
    "sc_artist_run",
    "confidence",
    "sc_name",
    "sc_id",
    "sc_artist_url",
    "sc_avatar",
    "sc_followers",
    "sc_song_run",
    "sc_song",
    "sc_song_id",
    "sc_song_url",
    "sc_song_duration",
    "sc_song_genre",
    "sc_song_access",
    "sc_song_label",
    "musiio_run",
    "musiio_genre",
    "musiio_genre_score",
    "musiio_genre_2",
    "musiio_genre_2_score",
    "musiio_genre_v3",
    "musiio_genre_v3_score",
    "musiio_mood",
    "musiio_mood_score",
    "musiio_mood_2",
    "musiio_mood_2_score",
    "musiio_mood_v3",
    "musiio_mood_v3_score",
]


def _filter_artist(raw: Dict) -> Dict:
    return {k: raw.get(k) for k in ARTIST_FIELDS if k in raw}


def delete_artist(artist_id: str) -> bool:
    resp = requests.delete(_url(f"artists/{artist_id}"), timeout=5)
    if resp.status_code == 404:
        return False
    resp.raise_for_status()
    return True
