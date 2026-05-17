import asyncio
import pytest
from search_utils import recursive_search


@pytest.mark.asyncio
async def test_recursive_search_finds_files_by_extension(tmp_path):
    folder = tmp_path / "docs"
    folder.mkdir()

    subfolder = folder / "subfolder"
    subfolder.mkdir()

    file1 = folder / "a.txt"
    file2 = subfolder / "b.txt"
    file3 = folder / "c.py"

    file1.write_text("hello")
    file2.write_text("world")
    file3.write_text("print('test')")

    stop_event = asyncio.Event()

    result = await recursive_search(folder, ".txt", stop_event)

    assert len(result) == 2
    assert file1 in result
    assert file2 in result
    assert file3 not in result


@pytest.mark.asyncio
async def test_recursive_search_stops_when_event_is_set(tmp_path):
    for i in range(15):
        file = tmp_path / f"file_{i}.txt"
        file.write_text("data")

    stop_event = asyncio.Event()
    stop_event.set()

    result = await recursive_search(tmp_path, ".txt", stop_event)

    assert result == []