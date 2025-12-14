from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Union

from artists.service import list_artists, get_one_artist, create_one_artist, update_one_artist, delete_one_artist
import requests

router = APIRouter()


class ArtistIn(BaseModel):
    name: Optional[str] = None
    sc_artist_run: Optional[str] = None
    confidence: Optional[int] = None
    sc_name: Optional[str] = None
    sc_id: Optional[int] = None
    sc_artist_url: Optional[str] = None
    sc_avatar: Optional[str] = None
    sc_followers: Optional[int] = None
    sc_song_run: Optional[str] = None
    sc_song: Optional[str] = None
    sc_song_id: Optional[int] = None
    sc_song_url: Optional[str] = None
    sc_song_duration: Optional[int] = None
    sc_song_genre: Optional[str] = None
    sc_song_access: Optional[str] = None
    sc_song_label: Optional[str] = None
    musiio_run: Optional[str] = None
    musiio_genre: Optional[str] = None
    musiio_genre_score: Optional[int] = None
    musiio_genre_2: Optional[str] = None
    musiio_genre_2_score: Optional[int] = None
    musiio_genre_v3: Optional[str] = None
    musiio_genre_v3_score: Optional[int] = None
    musiio_mood: Optional[str] = None
    musiio_mood_score: Optional[int] = None
    musiio_mood_2: Optional[str] = None
    musiio_mood_2_score: Optional[int] = None
    musiio_mood_v3: Optional[str] = None
    musiio_mood_v3_score: Optional[int] = None


class ArtistOut(ArtistIn):
    id: str
    # Xano may return `created_at` as an integer timestamp or a string.
    created_at: Optional[Union[str, int]] = None


@router.get("/", response_model=List[ArtistOut])
async def read_artists():
    # Disabled temporarily because upstream bulk list times out.
    # Prefer querying individual artists by id: GET /artists/{id}
    raise HTTPException(status_code=503, detail="Listing all artists is temporarily disabled due to upstream timeouts; use /artists/{id} to fetch individual records.")


@router.get("/{artist_id}", response_model=ArtistOut)
async def read_artist(artist_id: str):
    try:
        artist = get_one_artist(artist_id)
    except requests.exceptions.ReadTimeout:
        raise HTTPException(status_code=504, detail="Upstream timeout when querying Xano; try again later")
    except requests.exceptions.RequestException as exc:
        raise HTTPException(status_code=502, detail=f"Upstream error querying Xano: {exc}")

    if not artist:
        raise HTTPException(status_code=404, detail="Artist not found")
    return artist


@router.post("/", response_model=ArtistOut, status_code=201)
async def create_artist(payload: ArtistIn):
    try:
        return create_one_artist(payload.dict())
    except requests.exceptions.RequestException as exc:
        raise HTTPException(status_code=502, detail=f"Upstream error creating artist in Xano: {exc}")


@router.put("/{artist_id}", response_model=ArtistOut)
async def update_artist(artist_id: str, payload: ArtistIn):
    try:
        updated = update_one_artist(artist_id, payload.dict())
    except requests.exceptions.RequestException as exc:
        raise HTTPException(status_code=502, detail=f"Upstream error updating artist in Xano: {exc}")

    if not updated:
        raise HTTPException(status_code=404, detail="Artist not found")
    return updated


@router.delete("/{artist_id}")
async def remove_artist(artist_id: str):
    try:
        ok = delete_one_artist(artist_id)
    except requests.exceptions.RequestException as exc:
        raise HTTPException(status_code=502, detail=f"Upstream error deleting artist in Xano: {exc}")

    if not ok:
        raise HTTPException(status_code=404, detail="Artist not found")
    return {"deleted": True}
