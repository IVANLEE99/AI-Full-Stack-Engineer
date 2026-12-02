print("Hello World")
from faker import Faker
fake = Faker()
address = fake.address()


print(fake.name())
print(address)