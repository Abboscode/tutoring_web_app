import pytest
from httpx import AsyncClient,ASGITransport
from backend.main import app
from httpx import AsyncClient, ASGITransport
from pathlib import Path
from unittest.mock import patch, MagicMock
@pytest.mark.asyncio
async def test_root():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "World!"}


@pytest.mark.asyncio
async def test_serve_master_playlist_success():
    with patch('backend.main.VIDEO_DIR', Path(__file__).parent / "mock_videos"):
        mock_file = Path(__file__).parent / "mock_videos" / "1" / "master.m3u8"
        mock_file.parent.mkdir(parents=True, exist_ok=True)
        mock_file.write_text("#EXTM3U\n#EXT-X-VERSION:3\n")
        
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as ac:
            response = await ac.get("/video/1/master.m3u8")
        
        assert response.status_code == 200
        assert response.headers["media-type"] == "application/vnd.apple.mpegurl"
        
        mock_file.unlink()
        mock_file.parent.rmdir()


@pytest.mark.asyncio
async def test_serve_master_playlist_not_found():
    with patch('backend.main.VIDEO_DIR', Path(__file__).parent / "mock_videos"):
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as ac:
            response = await ac.get("/video/999/master.m3u8")
        
        assert response.status_code == 404
        assert response.json()["detail"] == "Master playlist not found"
