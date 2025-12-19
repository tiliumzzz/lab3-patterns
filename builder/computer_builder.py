from abc import ABC, abstractmethod

class Computer:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None
        self.gpu = None
        self.motherboard = None
        self.power_supply = None
    
    def __str__(self) -> str:
        return (
            " Собранный компьютер:\n"
            f"  • Процессор: {self.cpu}\n"
            f"  • Оперативная память: {self.ram}\n"
            f"  • Накопитель: {self.storage}\n"
            f"  • Видеокарта: {self.gpu}\n"
            f"  • Материнская плата: {self.motherboard}\n"
            f"  • Блок питания: {self.power_supply}"
        )

class ComputerBuilder(ABC):
    def __init__(self):
        self._computer = Computer()
    
    @abstractmethod
    def build_cpu(self):
        pass
    
    @abstractmethod
    def build_ram(self):
        pass
    
    @abstractmethod
    def build_storage(self):
        pass
    
    @abstractmethod
    def build_gpu(self):
        pass
    
    @abstractmethod
    def build_motherboard(self):
        pass
    
    @abstractmethod
    def build_power_supply(self):
        pass
    
    def get_computer(self) -> Computer:
        return self._computer

class GamingComputerBuilder(ComputerBuilder):
    def build_cpu(self):
        self._computer.cpu = "Intel Core i9-14900K (24 ядра, 5.8 GHz)"
        print("Устанавливаем игровой процессор...")
    
    def build_ram(self):
        self._computer.ram = "64GB DDR5 RAM (6000 MHz)"
        print("Устанавливаем игровую оперативную память...")
    
    def build_storage(self):
        self._computer.storage = "2TB NVMe SSD + 4TB HDD"
        print("Устанавливаем игровые накопители...")
    
    def build_gpu(self):
        self._computer.gpu = "NVIDIA RTX 4090 (24GB GDDR6X)"
        print("Устанавливаем игровую видеокарту...")
    
    def build_motherboard(self):
        self._computer.motherboard = "ASUS ROG Maximus Z790"
        print("Устанавливаем игровую материнскую плату...")
    
    def build_power_supply(self):
        self._computer.power_supply = "1200W 80+ Platinum"
        print("Устанавливаем блок питания для игрового ПК...")

class OfficeComputerBuilder(ComputerBuilder):
    def build_cpu(self):
        self._computer.cpu = "Intel Core i5-13400 (10 ядер, 4.6 GHz)"
        print("Устанавливаем офисный процессор...")
    
    def build_ram(self):
        self._computer.ram = "16GB DDR4 RAM (3200 MHz)"
        print("Устанавливаем офисную оперативную память...")
    
    def build_storage(self):
        self._computer.storage = "512GB NVMe SSD"
        print("Устанавливаем офисный накопитель...")
    
    def build_gpu(self):
        self._computer.gpu = "Intel UHD Graphics 730 (встроенная)"
        print("Используем встроенную графику...")
    
    def build_motherboard(self):
        self._computer.motherboard = "ASUS Prime B760M-K"
        print("Устанавливаем офисную материнскую плату...")
    
    def build_power_supply(self):
        self._computer.power_supply = "500W 80+ Bronze"
        print("Устанавливаем блок питания для офисного ПК...")

class Director:
    def __init__(self, builder: ComputerBuilder):
        self._builder = builder
    
    def build_computer(self):
        print("\n Начинаем сборку компьютера...")
        self._builder.build_motherboard()
        self._builder.build_cpu()
        self._builder.build_ram()
        self._builder.build_storage()
        self._builder.build_gpu()
        self._builder.build_power_supply()
        print(" Сборка завершена!\n")
    
    def change_builder(self, builder: ComputerBuilder):
        self._builder = builder


if __name__ == "__main__":
    print("=== Тестирование Builder ===")
    
    print("\n Собираем игровой компьютер:")
    gaming_builder = GamingComputerBuilder()
    director = Director(gaming_builder)
    director.build_computer()
    print(gaming_builder.get_computer())
    
    print("\n Собираем офисный компьютер:")
    office_builder = OfficeComputerBuilder()
    director.change_builder(office_builder)
    director.build_computer()
    print(office_builder.get_computer())
