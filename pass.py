# Write a Python program to check the validity of a password given by the user.
# Validation rules: Password must follow all the rules below.
# • At least 1 letter between [a-z] and 1 letter between [A-Z].
# • At least 1 number between [0-9].
# • At least 1 character from [$#@].
# • Minimum length 6 characters.
# • Maximum length 16 characters.
# [Hint: 'string.isupper()' will return 'True' if string is all capital.]


def passSet(str):

    if len(str) < 6  and len(str) > 16:
        return False
    # if str not in ['$', '#', '@']:
        # return False
    return True
print(passSet("$$@@@###@"))
