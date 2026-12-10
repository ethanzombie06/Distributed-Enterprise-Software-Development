from pyzeebe import ZeebeWorker

worker = ZeebeWorker()

@worker.task(task_type="verify-payment")
def verify_payment():
    return {
        "paymentApproved": True
    }

worker.work()