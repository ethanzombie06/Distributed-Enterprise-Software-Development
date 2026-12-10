from pyzeebe import ZeebeWorker

worker = ZeebeWorker()


@worker.task(task_type="send-customer-receipt")
def send_customer_receipt():
    print(
        f"Customer receipt sent"
    )

    return {
        "costumerReceiptSent": True
    }

worker.work()