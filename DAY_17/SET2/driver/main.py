from threading import Thread
from src.race_condition import BankAccount
from src.gil_demo import (
    io_task, cpu_task, run_sequential, run_thread_pool, run_process_pool
)
from src.transfer_service import TransferService
from src.transfer_procedure import TransferProcedure
from src.transfer_queue import run_queue


def race_demo():
    for protected in (False, True):
        account = BankAccount(1000)
        method = (account.withdraw_with_lock if protected
                  else account.withdraw_without_lock)
        threads = [Thread(target=method, args=(n,)) for n in (200, 300)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        label = "With lock:" if protected else "Without lock:"
        print(label, account.balance)
    print("Correct expected balance: 500")


def timing_demo():
    print("METHOD          I/O (SEC)     CPU (SEC)")
    for name, method in [
        ("Sequential", run_sequential), ("ThreadPool", run_thread_pool),
        ("ProcessPool", run_process_pool)
    ]:
        io_time, io_result = method(io_task, [1, 2, 3, 4])
        cpu_time, cpu_result = method(cpu_task, [2000000] * 4)
        assert io_result == [1, 2, 3, 4]
        assert len(set(cpu_result)) == 1
        print(f"{name:<15} {io_time:>9.4f} {cpu_time:>13.4f}")


def transfer_cases(service):
    for request in [(101, 102, 2000), (101, 102, 50000),
                    (101, 999, 1000), (101, 102, -500),
                    (101, 101, 100)]:
        print(f"{request}: {service.transfer(*request)}")
    service.show_accounts()


def main():
    print("SET 2 - BANK TRANSFER AND THREADING")
    race_demo()
    print("\nGIL TIMING COMPARISON")
    timing_demo()
    manual = TransferService()
    print("\nINITIAL BALANCES")
    manual.show_accounts()
    print("\nMANUAL TRANSACTIONS")
    transfer_cases(manual)

    print("\nSTORED PROCEDURE")
    transfer_cases(TransferProcedure())

    print("\nPRODUCER CONSUMER QUEUE")
    run_queue([(101, 102, 1000), (102, 103, 500),
               (103, 101, 2000), (101, 102, 50000),
               (101, 999, 1000)])
    manual.show_accounts()


if __name__ == "__main__":
    main()
