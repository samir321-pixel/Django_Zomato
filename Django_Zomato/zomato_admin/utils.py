import uuid


def Unique_Name(self):
    username = uuid.uuid4().hex[:6].upper()
    return username


def Unique_Password(self):
    password = uuid.uuid4().hex[:6].upper()
    return password
