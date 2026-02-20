"""
Test data generators using the Faker library.

Provides functions to generate realistic, randomized test data
so tests aren't coupled to hardcoded values.
"""

from faker import Faker

fake = Faker()


def generate_user():
    """Generate a random user payload for POST /users.

    Returns:
        dict with 'name', 'username', and 'email' fields.
    """
    return {
        "name": fake.name(),
        "username": fake.user_name(),
        "email": fake.email(),
    }


def generate_user_update():
    """Generate updated user data for PUT/PATCH /users.

    Returns:
        dict with 'name' and 'email' fields.
    """
    return {
        "name": fake.name(),
        "email": fake.email(),
    }


def generate_post():
    """Generate a random post payload for POST /posts.

    Returns:
        dict with 'title', 'body', and 'userId' fields.
    """
    return {
        "title": fake.sentence(nb_words=6),
        "body": fake.paragraph(nb_sentences=3),
        "userId": 1,
    }


# -- DummyJSON auth credentials --

DUMMYJSON_VALID_USERNAME = "emilys"
DUMMYJSON_VALID_PASSWORD = "emilyspass"
DUMMYJSON_INVALID_USERNAME = "nonexistent_user_xyz"
DUMMYJSON_INVALID_PASSWORD = "wrongpassword123"


# -- Heroku App credentials for UI tests --

HEROKU_VALID_USERNAME = "tomsmith"
HEROKU_VALID_PASSWORD = "SuperSecretPassword!"
HEROKU_INVALID_USERNAME = "invaliduser"
HEROKU_INVALID_PASSWORD = "wrongpassword"
