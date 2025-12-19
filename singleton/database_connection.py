class DatabaseConnection:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            print("Создаем НОВОЕ подключение к базе данных...")
            cls._instance = super().__new__(cls)
            cls._instance._connection = "Активное подключение к PostgreSQL"
            cls._instance._query_count = 0
        return cls._instance
    
    def execute_query(self, query: str) -> str:
        self._query_count += 1
        print(f"Выполняем запрос #{self._query_count}: {query}")
        return f"Результат запроса: '{query}' (выполнено запросов: {self._query_count})"
    
    def get_connection_info(self) -> str:
        return self._connection
    
    def close(self):
        print("Закрываем подключение к базе данных")
        self._connection = "Подключение закрыто"


if __name__ == "__main__":
    print("=== Тестирование Singleton ===")
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    
    print(f"db1 is db2: {db1 is db2}")
    print(f"Информация о подключении: {db1.get_connection_info()}")
    
    result1 = db1.execute_query("SELECT * FROM users")
    print(result1)
    
    result2 = db2.execute_query("SELECT * FROM orders")
    print(result2)
