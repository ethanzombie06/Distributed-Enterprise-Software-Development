import asyncio

from pyzeebe import ZeebeWorker, create_insecure_channel

async def main():
    worker = ZeebeWorker(create_insecure_channel("localhost:26500"))

    @worker.task(task_type="Decrease-stock")
    def decrease_stock(orderQuantity):
        current_stock = 10
        remaining_stock = current_stock - orderQuantity

        return {
            "remainingStock": remaining_stock
        }

    await worker.work()

asyncio.run(main())