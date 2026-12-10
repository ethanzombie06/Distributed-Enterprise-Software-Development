from pyzeebe import ZeebeWorker

worker = ZeebeWorker()


@worker.task(task_type="update-product-status")
def update_product(productId):
    print(
        f"Product {productId} marked unavailable"
    )

    return {
        "productStatus": "UNAVAILABLE"
    }

worker.work()