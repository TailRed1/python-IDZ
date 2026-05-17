async def producer(queue):
    for i in range(10):
        await queue.put(f"message_{i}")

    await queue.put(None)


async def consumer(queue, processed_messages):
    while True:
        item = await queue.get()

        if item is None:
            break

        processed_messages.append(item)