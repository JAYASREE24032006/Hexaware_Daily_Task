from threading import Lock, Barrier


class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.lock = Lock()
        self.barrier = Barrier(2)

    def withdraw_without_lock(self, amount):
        old_balance = self.balance
        self.barrier.wait()
        self.balance = old_balance - amount

    def withdraw_with_lock(self, amount):
        with self.lock:
            if self.balance >= amount:
                self.balance -= amount
