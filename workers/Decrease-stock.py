from pyzeebe import ZeebeWorker

worker = ZeebeWorker()

@worker.task(task_type="Decrease-stock")

def decrease_stock(orderQuantity):

    current_stock = 10
    remaining_stock = current_stock - orderQuantity

    return {
        "remaining-stock": remaining_stock
    }

worker.work()