from typing import Dict, List, Optional
import uuid

# Simple in-memory simulation of an RDS artists table that uses string UUID ids.

_artists: Dict[str, Dict] = {
    "11111111-1111-1111-1111-111111111111": {"id": "11111111-1111-1111-1111-111111111111", "name": "The Example Band"},
    "22222222-2222-2222-2222-222222222222": {"id": "22222222-2222-2222-2222-222222222222", "name": "Solo Artist"},
}


def get_all_artists() -> List[Dict]:
    return list(_artists.values())


def get_artist(artist_id: str) -> Optional[Dict]:
    return _artists.get(artist_id)


def create_artist(data: Dict) -> Dict:
    new_id = str(uuid.uuid4())
    artist = {"id": new_id, **data}
    _artists[new_id] = artist
    return artist


def update_artist(artist_id: str, data: Dict) -> Optional[Dict]:
    if artist_id not in _artists:
        return None
    _artists[artist_id].update(data)
    return _artists[artist_id]


def delete_artist(artist_id: str) -> bool:
    return _artists.pop(artist_id, None) is not None
