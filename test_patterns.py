import unittest
from singleton.database_connection import DatabaseConnection
from factory.notification_factory import (
    EmailNotificationFactory,
    SMSNotificationFactory,
    PushNotificationFactory,
    EmailNotification,
    SMSNotification,
    PushNotification
)
from abstract_factory.ui_factory import (
    WindowsUIFactory,
    MacOSUIFactory,
    WindowsButton,
    MacOSButton
)
from builder.computer_builder import (
    GamingComputerBuilder,
    OfficeComputerBuilder,
    Director,
    Computer
)


class TestSingleton(unittest.TestCase):
    
    def test_single_instance(self):
        db1 = DatabaseConnection()
        db2 = DatabaseConnection()
        self.assertIs(db1, db2, "Singleton должен возвращать один и тот же экземпляр")
    
    def test_query_execution(self):
        db = DatabaseConnection()
        result = db.execute_query("TEST QUERY")
        self.assertIn("TEST QUERY", result)
        self.assertIn("Результат запроса", result)


class TestFactoryMethod(unittest.TestCase):
    
    def test_email_factory(self):
        factory = EmailNotificationFactory()
        notification = factory.create_notification()
        self.assertIsInstance(notification, EmailNotification)
        
        result = notification.send("Test message")
        self.assertIn("Email отправлен", result)
    
    def test_sms_factory(self):
        factory = SMSNotificationFactory()
        notification = factory.create_notification()
        self.assertIsInstance(notification, SMSNotification)
        
        result = notification.send("Test message")
        self.assertIn("SMS отправлено", result)
    
    def test_push_factory(self):
        factory = PushNotificationFactory()
        notification = factory.create_notification()
        self.assertIsInstance(notification, PushNotification)
        
        result = notification.send("Test message")
        self.assertIn("Push-уведомление", result)


class TestAbstractFactory(unittest.TestCase):
    
    def test_windows_factory(self):
        factory = WindowsUIFactory()
        
        button = factory.create_button()
        checkbox = factory.create_checkbox()
        text_field = factory.create_text_field()
        
        self.assertIsInstance(button, WindowsButton)
        self.assertIn("Windows", button.render())
        self.assertIn("Windows", checkbox.render())
        self.assertIn("Windows", text_field.render())
    
    def test_macos_factory(self):
        factory = MacOSUIFactory()
        
        button = factory.create_button()
        self.assertIsInstance(button, MacOSButton)
        self.assertIn("macOS", button.render())


class TestBuilder(unittest.TestCase):
    
    def test_gaming_computer_builder(self):
        builder = GamingComputerBuilder()
        director = Director(builder)
        director.build_computer()
        
        computer = builder.get_computer()
        self.assertIsInstance(computer, Computer)
        self.assertIn("Intel Core i9", computer.cpu)
        self.assertIn("64GB", computer.ram)
        self.assertIn("RTX 4090", computer.gpu)
    
    def test_office_computer_builder(self):
        builder = OfficeComputerBuilder()
        director = Director(builder)
        director.build_computer()
        
        computer = builder.get_computer()
        self.assertIsInstance(computer, Computer)
        self.assertIn("Intel Core i5", computer.cpu)
        self.assertIn("16GB", computer.ram)
        self.assertIn("встроенная", computer.gpu)


def run_tests():
    print("=" * 70)
    print(" ЗАПУСК ТЕСТОВ ДЛЯ ПАТТЕРНОВ ПРОЕКТИРОВАНИЯ")
    print("=" * 70)

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(TestSingleton))
    suite.addTests(loader.loadTestsFromTestCase(TestFactoryMethod))
    suite.addTests(loader.loadTestsFromTestCase(TestAbstractFactory))
    suite.addTests(loader.loadTestsFromTestCase(TestBuilder))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n" + "=" * 70)
    print(" РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ:")
    print(f"   Всего тестов: {result.testsRun}")
    print(f"   Успешно: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"   Ошибок: {len(result.errors)}")
    print(f"   Провалов: {len(result.failures)}")
    
    if result.wasSuccessful():
        print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
    else:
        print("ЕСТЬ ПРОБЛЕМЫ С ТЕСТАМИ")
    
    return result


if __name__ == "__main__":
    run_tests()
