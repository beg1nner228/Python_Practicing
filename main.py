class Animal:
    def make_sound(self):
        pass  # Базовый метод, который мы будем переопределять

class Dog(Animal):
    def make_sound(self):
        return "Гав-гав!"

class Cat(Animal):
    def make_sound(self):
        return "Мяу!"

# Функция, которая принимает ЛЮБОЕ животное и заставляет его звучать
def introduce_animal(animal_object):
    print(animal_object.make_sound())

# Создаем объекты
sharik = Dog()
barsik = Cat()

# Передаем их в ОДНУ И ТУ ЖЕ функцию
introduce_animal(sharik)  # Выведет: Гав-гав!
introduce_animal(barsik)  # Выведет: Мяу!