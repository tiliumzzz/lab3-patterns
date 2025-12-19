from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

class Checkbox(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

class TextField(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

class WindowsButton(Button):
    def render(self) -> str:
        return "Кнопка Windows (синий цвет, закругленные углы)"

class WindowsCheckbox(Checkbox):
    def render(self) -> str:
        return "Чекбокс Windows (синяя галочка)"

class WindowsTextField(TextField):
    def render(self) -> str:
        return "Текстовое поле Windows (Arial, 11pt)"

class MacOSButton(Button):
    def render(self) -> str:
        return "Кнопка macOS (серый градиент, скругленные углы)"

class MacOSCheckbox(Checkbox):
    def render(self) -> str:
        return "Чекбокс macOS (анимация при нажатии)"

class MacOSTextField(TextField):
    def render(self) -> str:
        return "Текстовое поле macOS (San Francisco, 13pt)"

class UIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass
    
    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass
    
    @abstractmethod
    def create_text_field(self) -> TextField:
        pass

class WindowsUIFactory(UIFactory):
    def create_button(self) -> Button:
        return WindowsButton()
    
    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()
    
    def create_text_field(self) -> TextField:
        return WindowsTextField()

class MacOSUIFactory(UIFactory):
    def create_button(self) -> Button:
        return MacOSButton()
    
    def create_checkbox(self) -> Checkbox:
        return MacOSCheckbox()
    
    def create_text_field(self) -> TextField:
        return MacOSTextField()


if __name__ == "__main__":
    print("=== Тестирование Abstract Factory ===")
    
    print("\n Создаем интерфейс для Windows:")
    windows_factory = WindowsUIFactory()
    print(windows_factory.create_button().render())
    print(windows_factory.create_checkbox().render())
    print(windows_factory.create_text_field().render())
    
    print("\n Создаем интерфейс для macOS:")
    macos_factory = MacOSUIFactory()
    print(macos_factory.create_button().render())
    print(macos_factory.create_checkbox().render())
    print(macos_factory.create_text_field().render())
