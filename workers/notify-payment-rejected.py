from pyzeebe import ZeebeWorker

worker = ZeebeWorker()


@worker.task(task_type="notify-payment-rejected")
def notify_payment_rejected(customerEmail):
    print(
        f"Payment rejected notification sent to {customerEmail}"
    )

    return {
        "notificationSent": True
    }

worker.work()