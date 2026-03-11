import re


def validate_email(email: str):

    pattern = r"[^@]+@[^@]+\.[^@]+"

    return re.match(pattern, email)