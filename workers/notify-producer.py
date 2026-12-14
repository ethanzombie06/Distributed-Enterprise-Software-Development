import asyncio

from pyzeebe import ZeebeWorker, create_insecure_channel

async def main():
    worker = ZeebeWorker(create_insecure_channel("localhost:26500"))

    @worker.task(task_type="notify-producer")
    def notify_producer():
        print("Producer notified that stock is exhausted")

        return {
            "producerNotified": True
        }

    await worker.work()

asyncio.run(main())