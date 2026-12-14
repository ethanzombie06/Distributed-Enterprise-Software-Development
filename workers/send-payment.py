import asyncio

from pyzeebe import ZeebeWorker, create_insecure_channel

async def main():
    worker = ZeebeWorker(create_insecure_channel("localhost:26500"))

    @worker.task(task_type="send-payment")
    def send_payment(productID, orderQuantity):
        return {
            "paymentApproved": True
        }

    await worker.work()

asyncio.run(main())
