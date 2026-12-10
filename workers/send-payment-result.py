from pyzeebe import ZeebeWorker

worker = ZeebeWorker()

@worker.task(task_type="send-payment-result")
def verify_payment():
    return {
        "paymentApproved": True
    }

worker.work()