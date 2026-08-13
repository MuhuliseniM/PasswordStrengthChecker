from common_passwords import is_common_password

def upperCase_check(password):
    for character in password:
        if 65<= ord(character) <=90:
            return True
    return False

def lowerCase_check(password):
    for character in password:
        if 97<= ord(character) <=122:
            return True
    return False

def number_check(password):
    for character in password:
        if 48<= ord(character) <=57:
            return True
    return False

def specialCharacters_check(password):
    for character in password:
        if (33 <= ord(character) <= 47) or (58 <= ord(character) <= 64):
            return True
    return False

def analyse_password(password):
    if len(password) < 12:
        return "Weak password!"
    
    if is_common_password(password):
        return "Weak password!"

    check = {"uppercase":upperCase_check(password), "lowercase":lowerCase_check(password), "numbers":number_check(password), "special":specialCharacters_check(password)}
    strength = list(check.values()).count(True)

    if strength <= 1:
        return "Weak password"
    elif strength <= 3:
        return "Medium password"
    else:
        return "Strong password"

