class Person:
    def __init__(self, name, device_type, browser, sex, age, bill, region):
        self.__name = name
        self.__device_type = device_type
        self.__browser = browser
        self.__sex = sex
        self.__age = age
        self.__bill = bill
        self.__region = region

    @property
    def name(self):
        return self.__name

    @property
    def device_type(self):
        correction = {
            'mobile': "с мобильного браузера", 'tablet': "с планшетного браузера",
            "laptop": "с ноутбука, браузер", "desktop": "с компьютера, браузер"
        }
        return correction[self.__device_type]

    @property
    def browser(self):
        return self.__browser

    @property
    def sex(self):
        correct = { 'male': "мужского пола", 'female': "женского пола" }
        return correct[self.__sex]

    @property
    def age(self):
        return self.__age

    @property
    def bill(self):
        return self.__bill

    @property
    def region(self):
        return self.__region

    @property
    def action(self):
        return "совершил покупку" if self.__sex == "male" else "совершила покупку"
