from faker import Faker

fake = Faker()


def generate_user_data():
    return {
        "email": fake.unique.email(),
        "password": fake.password(length=10),
        "name": fake.first_name()
    }


class ResponseMessages:
    USER_EXISTS = "User already exists"
    REQUIRED_FIELDS = "Email, password and name are required fields"
    INCORRECT_LOGIN = "email or password are incorrect"
    NO_INGREDIENTS = "Ingredient ids must be provided"
