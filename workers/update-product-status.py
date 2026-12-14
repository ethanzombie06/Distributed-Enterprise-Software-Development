import asyncio

from pyzeebe import ZeebeWorker, create_insecure_channel

async def main():
    worker = ZeebeWorker(create_insecure_channel("localhost:26500"))

    @worker.task(task_type="update-product-status")
    def update_product(productId):
        print(f"Product {productId} marked unavailable")

        return {
            "productStatus": "UNAVAILABLE"
        }

    await worker.work()

asyncio.run(main())