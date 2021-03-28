import uuid


def Unique_Name(self):
    username = uuid.uuid4().hex[:6].upper()
    return username
