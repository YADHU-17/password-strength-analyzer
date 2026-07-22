import secrets
import string

class PasswordGenerator:
    @staticmethod
    def generate(length: int = 16, use_upper: bool = True, use_digits: bool = True, use_symbols: bool = True) -> str:
        if length < 8:
            length = 8

        chars = string.ascii_lowercase
        guaranteed = [secrets.choice(string.ascii_lowercase)]

        if use_upper:
            chars += string.ascii_uppercase
            guaranteed.append(secrets.choice(string.ascii_uppercase))
        if use_digits:
            chars += string.digits
            guaranteed.append(secrets.choice(string.digits))
        if use_symbols:
            symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
            chars += symbols
            guaranteed.append(secrets.choice(symbols))

        # Fill remaining positions
        remaining_length = length - len(guaranteed)
        password_list = guaranteed + [secrets.choice(chars) for _ in range(remaining_length)]
        
        # Shuffle using cryptographically secure random source
        secrets.SystemRandom().shuffle(password_list)
        return "".join(password_list)