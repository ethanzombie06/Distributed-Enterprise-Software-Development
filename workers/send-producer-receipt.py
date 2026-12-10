from pyzeebe import ZeebeWorker

worker = ZeebeWorker()


@worker.task(task_type="send-producer-receipt")
def send_producer_receipt():
    print(
        f"Producer receipt sent"
    )

    return {
        "producerReceiptSent": True
    }

worker.work()