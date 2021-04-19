import uuid


def Unique_Name():
    username = uuid.uuid4().hex[:7].upper()
    username = "{}{}".format("zd_service", username)
    print(username)
    return username


def Unique_Password():
    password = uuid.uuid4().hex[:7].upper()
    password = "{}{}".format("zd_service", password)
    print(password)
    return password
