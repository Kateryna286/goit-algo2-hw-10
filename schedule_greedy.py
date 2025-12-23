from dataclasses import dataclass, field
from typing import List, Set, Optional

@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: Set[str]

    assigned_subjects: Set[str] = field(default_factory=set)


def create_schedule(subjects: Set[str], teachers: List[Teacher]) -> Optional[List[Teacher]]:
    """
    Жадібний алгоритм покриття множини:
    на кожному кроці вибираємо викладача, який покриває найбільше ще не покритих предметів.
    Якщо таких кілька — обираємо наймолодшого.
    Повертає список викладачів, яким призначено хоча б 1 предмет, або None, якщо покриття неможливе.
    """
    uncovered = set(subjects)
    selected: List[Teacher] = []

    # На випадок повторного запуску — очистимо попередні призначення
    for t in teachers:
        t.assigned_subjects.clear()

    while uncovered:
        best_teacher = None
        best_cover: Set[str] = set()

        for t in teachers:
            cover = t.can_teach_subjects & uncovered  # які предмети цей викладач може закрити зараз
            if not cover:
                continue

            if (
                best_teacher is None
                or len(cover) > len(best_cover)
                or (len(cover) == len(best_cover) and t.age < best_teacher.age)
            ):
                best_teacher = t
                best_cover = cover

        # Ніхто не може покрити жоден із непокритих предметів
        if best_teacher is None:
            return None

        # Призначаємо викладачу всі предмети, які він може закрити серед непокритих
        best_teacher.assigned_subjects = set(best_cover)
        selected.append(best_teacher)

        # Прибираємо покриті предмети
        uncovered -= best_cover

    return selected


if __name__ == "__main__":
    # Множина предметів
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}

    # Створення списку викладачів
    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {"Математика", "Фізика"}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {"Інформатика", "Математика"}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {"Фізика", "Інформатика"}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
