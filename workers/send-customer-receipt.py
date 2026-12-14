import asyncio

from pyzeebe import ZeebeWorker, create_insecure_channel

async def main():
    worker = ZeebeWorker(create_insecure_channel("localhost:26500"))

    @worker.task(task_type="send-customer-receipt")
    def send_customer_receipt():
        print("Customer receipt sent")

        return {
            "costumerReceiptSent": True
        }

    await worker.work()

asyncio.run(main())