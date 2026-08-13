from pathlib import Path

WORDLIST_PATH = Path(__file__).parent / "wordlists" / "rockyou.txt"

def load_common_passwords():
    common_passwords = set()

    with open(WORDLIST_PATH, "r", encoding="latin-1") as file:
        for line in file:
            password = line.strip()

            if password:
                common_passwords.add(password)

    return common_passwords

COMMON_PASSWORDS = load_common_passwords()

def is_common_password(password):
    return password in COMMON_PASSWORDS