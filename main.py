print("=" * 70)
print(" ЛАБОРАТОРНАЯ РАБОТА 3: ПОРОЖДАЮЩИЕ ПАТТЕРНЫ ПРОЕКТИРОВАНИЯ")
print("=" * 70)

from singleton.database_connection import DatabaseConnection
from factory.notification_factory import (
    EmailNotificationFactory,
    SMSNotificationFactory,
    PushNotificationFactory
)
from abstract_factory.ui_factory import (
    WindowsUIFactory,
    MacOSUIFactory
)
from builder.computer_builder import (
    GamingComputerBuilder,
    OfficeComputerBuilder,
    Director
)


def demo_singleton():
    print("\n" + "=" * 60)
    print(" ДЕМОНСТРАЦИЯ SINGLETON (ОДИНОЧКА)")
    print("=" * 60)
    
    print("\n1. Создаем 'разные' подключения к базе данных:")
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    db3 = DatabaseConnection()
    
    print(f"\n2. Проверяем, что это один и тот же объект:")
    print(f"   db1 is db2: {db1 is db2}")
    print(f"   db1 is db3: {db1 is db3}")
    
    print(f"\n3. Информация о подключении:")
    print(f"   {db1.get_connection_info()}")
    
    print("\n4. Выполняем запросы через 'разные' подключения:")
    result1 = db1.execute_query("SELECT * FROM users")
    print(f"   Через db1: {result1}")
    
    result2 = db2.execute_query("SELECT * FROM orders")
    print(f"   Через db2: {result2}")
    
    result3 = db3.execute_query("SELECT COUNT(*) FROM products")
    print(f"   Через db3: {result3}")
    
    print("\n5. Закрываем подключение:")
    db1.close()
    print(f"   Текущий статус: {db1.get_connection_info()}")
    
    return db1, db2, db3


def demo_factory_method():
    print("\n" + "=" * 60)
    print(" ДЕМОНСТРАЦИЯ FACTORY METHOD (ФАБРИЧНЫЙ МЕТОД)")
    print("=" * 60)
    
    print("\n📌 Создаем разные фабрики уведомлений:")
    email_factory = EmailNotificationFactory()
    sms_factory = SMSNotificationFactory()
    push_factory = PushNotificationFactory()
    
    print("\n Создаем и отправляем Email уведомление:")
    email_notification = email_factory.create_notification()
    email_result = email_notification.send("Ваш заказ #12345 готов к выдаче!")
    print(f"   Результат: {email_result}")
    
    print("\n Создаем и отправляем SMS уведомление:")
    sms_notification = sms_factory.create_notification()
    sms_result = sms_notification.send("Напоминаем о встрече завтра в 10:00")
    print(f"   Результат: {sms_result}")
    
    print("\n Создаем и отправляем Push уведомление:")
    push_notification = push_factory.create_notification()
    push_result = push_notification.send("У вас новое сообщение!")
    print(f"   Результат: {push_result}")
    
    return [email_notification, sms_notification, push_notification]


def demo_abstract_factory():
    print("\n" + "=" * 60)
    print(" ДЕМОНСТРАЦИЯ ABSTRACT FACTORY (АБСТРАКТНАЯ ФАБРИКА)")
    print("=" * 60)
    
    print("\n1. Создаем интерфейс для Windows:")
    windows_factory = WindowsUIFactory()
    
    windows_components = [
        windows_factory.create_button(),
        windows_factory.create_checkbox(),
        windows_factory.create_text_field()
    ]
    
    print("   Созданные компоненты Windows:")
    for i, component in enumerate(windows_components, 1):
        print(f"   {i}. {component.render()}")
    
    print("\n2. Создаем интерфейс для macOS:")
    macos_factory = MacOSUIFactory()
    
    macos_components = [
        macos_factory.create_button(),
        macos_factory.create_checkbox(),
        macos_factory.create_text_field()
    ]
    
    print("   Созданные компоненты macOS:")
    for i, component in enumerate(macos_components, 1):
        print(f"   {i}. {component.render()}")
    
    print("\n Все компоненты каждого семейства имеют единый стиль!")
    
    return {
        "windows": windows_components,
        "macos": macos_components
    }


def demo_builder():
    print("\n" + "=" * 60)
    print(" ДЕМОНСТРАЦИЯ BUILDER (СТРОИТЕЛЬ)")
    print("=" * 60)
    
    print("\n1. Собираем игровой компьютер:")
    gaming_builder = GamingComputerBuilder()
    director = Director(gaming_builder)
    director.build_computer()
    gaming_computer = gaming_builder.get_computer()
    print(gaming_computer)
    
    print("\n" + "-" * 50)
    print("\n2. Собираем офисный компьютер:")
    office_builder = OfficeComputerBuilder()
    director.change_builder(office_builder)
    director.build_computer()
    office_computer = office_builder.get_computer()
    print(office_computer)
    
    print("\n Оба компьютера собраны по одному процессу, но с разными комплектующими!")
    
    return gaming_computer, office_computer


def main():
    print("\n" + "=" * 70)
    print(" ЗАПУСК ДЕМОНСТРАЦИИ ВСЕХ ПАТТЕРНОВ")
    print("=" * 70)
    
    singleton_results = demo_singleton()
    factory_results = demo_factory_method()
    abstract_factory_results = demo_abstract_factory()
    builder_results = demo_builder()
    
    print("\n" + "=" * 70)
    print(" ДЕМОНСТРАЦИЯ УСПЕШНО ЗАВЕРШЕНА!")
    print("=" * 70)
    
    print("\n ИТОГИ ДЕМОНСТРАЦИИ:")
    print(f"   • Singleton: Создано 1 реальное подключение (3 ссылки)")
    print(f"   • Factory Method: Создано 3 типа уведомлений")
    print(f"   • Abstract Factory: Создано 2 семейства UI-компонентов")
    print(f"   • Builder: Собрано 2 компьютера разных конфигураций")
    
    return {
        "singleton": singleton_results,
        "factory_method": factory_results,
        "abstract_factory": abstract_factory_results,
        "builder": builder_results
    }


if __name__ == "__main__":
    results = main()
    
    print("\n" + "=" * 70)
    print(" ДОПОЛНИТЕЛЬНАЯ ПРОВЕРКА РАБОТЫ ПАТТЕРНОВ")
    print("=" * 70)
    
    from singleton.database_connection import DatabaseConnection
    final_db = DatabaseConnection()
    print(f"\nФинальная проверка Singleton:")
    print(f"Количество выполненных запросов в БД: {final_db.execute_query('SELECT 1')}")
    
    print("\n Все паттерны работают корректно!")
