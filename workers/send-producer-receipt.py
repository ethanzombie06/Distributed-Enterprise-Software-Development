import asyncio

from pyzeebe import ZeebeWorker, create_insecure_channel

async def main():
    worker = ZeebeWorker(create_insecure_channel("localhost:26500"))

    @worker.task(task_type="send-producer-receipt")
    def send_producer_receipt():
        print("Producer receipt sent")

        return {
            "producerReceiptSent": True
        }

    await worker.work()

asyncio.run(main())