from Person import Person


def correction_data_method(file1, file2):
    with open(file1, 'r') as clients_file, open(file2, 'w', encoding="utf-8") as result_file:
        clients_file.readline()
        for line in clients_file:
            data = line.strip().split(',')
            client = Person(data[0], data[1], data[2], data[3], data[4], data[5] , data[6])

            result_file.write(
                f"Пользователь {client.name} {client.sex}, {client.age} лет {client.action} на {client.bill} у.е. "
                f"{client.device_type} {client.browser}. Регион, из которого совершалась покупка: {client.region}\n"
            )


try:
    correction_data_method("web_clients_correct.csv", "result.txt")
except FileNotFoundError:
    print('File "web_clients_correct.csv" not found')