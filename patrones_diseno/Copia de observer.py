class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer):
        try:
            self._observers.remove(observer)
        except ValueError:
            pass

    def notify(self, message):
        for observer in self._observers:
            observer.update(message)


class Observer:
    def update(self, message):
        pass


class EmailNotifier(Observer):
    def update(self, message):
        print(f"Enviando email: {message}")


class SMSNotifier(Observer):
    def update(self, message):
        print(f"Enviando SMS: {message}")


class NotificationSystem(Subject):
    def send_notification(self, message):
        print(f"\nSistema enviando notificación: {message}")
        self.notify(message)