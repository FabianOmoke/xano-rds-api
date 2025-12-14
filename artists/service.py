from typing import Dict, List, Optional

from data.xano_client import get_all_artists as db_get_all, get_artist as db_get, create_artist as db_create, update_artist as db_update, delete_artist as db_delete


def list_artists() -> List[Dict]:
    return db_get_all()


def get_one_artist(artist_id: str) -> Optional[Dict]:
    return db_get(artist_id)


def create_one_artist(data: Dict) -> Dict:
    return db_create(data)


def update_one_artist(artist_id: str, data: Dict) -> Optional[Dict]:
    return db_update(artist_id, data)


def delete_one_artist(artist_id: str) -> bool:
    return db_delete(artist_id)
