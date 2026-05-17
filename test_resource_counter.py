import asyncio
import pytest
from resource_counter import UnsafeResourceCounter, SafeResourceCounter


async def worker(counter):
    for _ in range(10):
        await counter.increment()


@pytest.mark.asyncio
async def test_unsafe_counter_has_race_condition():
    counter = UnsafeResourceCounter()

    tasks = [worker(counter) for _ in range(100)]
    await asyncio.gather(*tasks)

    assert counter.value < 1000


@pytest.mark.asyncio
async def test_safe_counter_works_correctly():
    counter = SafeResourceCounter()

    tasks = [worker(counter) for _ in range(100)]
    await asyncio.gather(*tasks)

    assert counter.value == 1000