# TODO Напишите функцию find_common_participants
def find_common_participants(group1, group2, separator=","):
    # 1. разбил строки на списки участников по разделителю
    list1 = group1.split(separator)
    list2 = group2.split(separator)

    # 2. создал пустой список для общих участников
    common = []

    # 3. сначала по первому, проверяем есть ли человек во втором
    for person in list1:
        if person in list2:
            common.append(person)

    # 4. по алфавиту
    common.sort()

    # 5. возврат результата
    return common


# данные из задания
participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# TODO Проверьте работу функции с разделителем отличным от запятой
# передал списки через разделитель
result = find_common_participants(participants_first_group, participants_second_group, "|")
print("Общие участники:", result)