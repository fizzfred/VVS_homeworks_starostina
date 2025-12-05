import math

class Kalk:
    class BasicCalculator:
        def __init__(self):
            self.result = 0

        def plus(self, a, b):
            return a + b

        def minus(self, a, b):
            return a - b

        def multiply(self, a, b):
            return a * b

        def divide(self, a, b):
            return a / b

    class EngineeringCalculator:
        def __init__(self):
            self.result = 0

        def sin(self, a):
            return math.sin(math.radians(a))

        def cos(self, a):
            return math.cos(math.radians(a))

        def tan(self, a):
            return math.tan(math.radians(a))

    def __init__(self):
        self.basic = self.BasicCalculator()
        self.engineering = self.EngineeringCalculator()
        self.current_result = 0
        self.is_engineering_mode = False

    def calculate(self):
        print("Для переключения режима введите 'eng'")
        print()

        try:
            self.current_result = float(input("Введите число: "))
        except ValueError:
            print("Некорректный ввод числа.")
            return

        while True:
            operator = input("Введите оператор (+, -, *, /,  sin, cos, tan =): ").strip().lower()

            if operator == '=':
                print(f"Результат: {self.current_result}")
                break
            elif operator == 'eng':
                self.is_engineering_mode = not self.is_engineering_mode
                mode = "инженерный" if self.is_engineering_mode else "обычный"
                print(f"Режим переключен на {mode}")
                continue

            unary_operations = ['sqrt', 'sin', 'cos', 'tan']
            binary_operations = ['+', '-', '*', '/', '^', 'log']

            if operator in unary_operations and self.is_engineering_mode:
                try:
                    if operator == 'sqrt':
                        if self.current_result < 0:
                            print("Ошибка: невозможно взять корень из отрицательного числа.")
                            continue
                        self.current_result = math.sqrt(self.current_result)
                    elif operator == 'sin':
                        self.current_result = self.engineering.sin(self.current_result)
                    elif operator == 'cos':
                        self.current_result = self.engineering.cos(self.current_result)
                    elif operator == 'tan':
                        self.current_result = self.engineering.tan(self.current_result)

                    print(f"Результат: {self.current_result}")
                except ValueError as e:
                    print(f"Ошибка: {e}")
                continue

            elif operator in binary_operations:
                try:
                    second_num_input = input("Введите второе число: ")
                    second_num = float(second_num_input)

                    if operator == '+':
                        self.current_result = self.basic.plus(self.current_result, second_num)
                    elif operator == '-':
                        self.current_result = self.basic.minus(self.current_result, second_num)
                    elif operator == '*':
                        self.current_result = self.basic.multiply(self.current_result, second_num)
                    elif operator == '/':
                        self.current_result = self.basic.divide(self.current_result, second_num)
                    
                    print(f"Результат: {self.current_result}")

                except ValueError:
                    print("Некорректный ввод числа.")
                except ZeroDivisionError:
                    print("Ошибка: деление на ноль!")
                continue
            else:
                if not self.is_engineering_mode and operator in ['sin', 'cos', 'tan']:
                    print("Введите 'eng' для переключения режима.")
                else:
                    print("Ошибка: неизвестная операция!")