from pyzeebe import ZeebeWorker

worker = ZeebeWorker()


@worker.task(task_type="notify-producer")
def notify_producer():
    print(
        f"Producer notified that stock is exhausted"
    )

    return {
        "producerNotified": True
    }

worker.work()