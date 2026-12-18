from queue import Queue
from threading import Thread
from src.transfer_procedure import TransferProcedure


def producer(requests, request):
    requests.put(request)


def worker(requests):
    service = TransferProcedure()
    while True:
        request = requests.get()
        try:
            if request is None:
                return
            print(f"{request}: {service.transfer(*request)}")
        except Exception as e:
            print("Worker error:", e)
        finally:
            requests.task_done()


def run_queue(items):
    requests = Queue()
    consumer = Thread(target=worker, args=(requests,))
    consumer.start()
    producers = [Thread(target=producer, args=(requests, item))
                 for item in items]
    for thread in producers:
        thread.start()
    for thread in producers:
        thread.join()
    requests.join()
    requests.put(None)
    consumer.join()
    print("Worker stopped")
