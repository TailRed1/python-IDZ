import asyncio
from pathlib import Path


async def recursive_search(directory, extension, stop_event):
    found_files = []

    for path in Path(directory).rglob("*"):
        if stop_event.is_set():
            break

        await asyncio.sleep(0)

        if path.is_file() and path.suffix == extension:
            found_files.append(path)

    return found_files