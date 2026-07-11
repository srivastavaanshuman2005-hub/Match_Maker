def verify(name1, age1, gender1, hobbies1, name2, age2, gender2, hobbies2):
    data = [name1, int(age1), gender1, hobbies1]
    data2 = [name2, int(age2), gender2, hobbies2]

    if data[3] == data2[3]:
        result = "it's a match"
    else:
        result = "it's not a match"

    return result