
class Client:
    def __init__(self, name, city, monthly_fee):
        self.name = name
        self.city = city
        self.monthly_fee = monthly_fee

    def annual_value(self):
        return self.monthly_fee * 12

    def details(self):
        print("Client Name:", self.name)
        print("City:", self.city)
        print("Monthly Fee:", self.monthly_fee)
        print("Annual Value:", self.annual_value())


client1 = Client("Shreya", "Ahmedabad", 10000)

client1.details()
