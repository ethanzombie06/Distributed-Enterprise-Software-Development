import asyncio

from pyzeebe import ZeebeWorker, create_insecure_channel

async def main():
    worker = ZeebeWorker(create_insecure_channel("localhost:26500"))

    @worker.task(task_type="notify-payment-rejected")
    def notify_payment_rejected(customerEmail):
        print(f"Payment rejected notification sent to {customerEmail}")

        return {
            "notificationSent": True
        }

    await worker.work()

asyncio.run(main())