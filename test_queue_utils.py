import asyncio
import pytest
from queue_utils import producer, consumer


@pytest.mark.asyncio
async def test_consumer_processes_all_messages_before_stop():
    queue = asyncio.Queue()
    processed_messages = []

    consumer_task = asyncio.create_task(consumer(queue, processed_messages))

    await producer(queue)
    await consumer_task

    assert len(processed_messages) == 10