from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message: str) -> str:
        pass

class EmailNotification(Notification):
    def send(self, message: str) -> str:
        return f"Email отправлен: {message}"

class SMSNotification(Notification):
    def send(self, message: str) -> str:
        return f"SMS отправлено: {message}"

class PushNotification(Notification):
    def send(self, message: str) -> str:
        return f"Push-уведомление: {message}"

class NotificationFactory(ABC):
    @abstractmethod
    def create_notification(self) -> Notification:
        pass

class EmailNotificationFactory(NotificationFactory):
    def create_notification(self) -> Notification:
        print("Создаем Email уведомление...")
        return EmailNotification()

class SMSNotificationFactory(NotificationFactory):
    def create_notification(self) -> Notification:
        print("Создаем SMS уведомление...")
        return SMSNotification()

class PushNotificationFactory(NotificationFactory):
    def create_notification(self) -> Notification:
        print("Создаем Push уведомление...")
        return PushNotification()


if __name__ == "__main__":
    print("=== Тестирование Factory Method ===")
    
    factories = [
        EmailNotificationFactory(),
        SMSNotificationFactory(),
        PushNotificationFactory()
    ]
    
    for factory in factories:
        notification = factory.create_notification()
        result = notification.send("Ваш заказ готов!")
        print(result)
