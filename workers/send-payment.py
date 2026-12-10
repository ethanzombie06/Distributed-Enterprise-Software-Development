from pyzeebe import ZeebeWorker

worker = ZeebeWorker()

@worker.task(task_type="send-payment")
def send_payment(productId, orderQuantity):
    return {
        "paymentApproved": True
    }

worker.work()
