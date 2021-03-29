import uuid


def Unique_Name(self):
    username = uuid.uuid4().hex[:8].upper()
    return username
