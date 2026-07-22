import math
import re

COMMON_WEAK_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "admin",
    "welcome", "login", "p@ssword", "iloveyou"
}

class PasswordValidator:
    def __init__(self, password: str):
        self.password = password
        self.length = len(password)

    def calculate_pool_size(self) -> int:
        pool = 0
        if re.search(r'[a-z]', self.password):
            pool += 26
        if re.search(r'[A-Z]', self.password):
            pool += 26
        if re.search(r'[0-9]', self.password):
            pool += 10
        if re.search(r'[^a-zA-Z0-9]', self.password):
            pool += 32
        return pool

    def calculate_entropy(self) -> float:
        pool_size = self.calculate_pool_size()
        if pool_size == 0 or self.length == 0:
            return 0.0
        return round(self.length * math.log2(pool_size), 2)

    def check_weaknesses(self) -> list[str]:
        weaknesses = []
        
        if self.length < 12:
            weaknesses.append("Length is under 12 characters.")
        if not re.search(r'[A-Z]', self.password):
            weaknesses.append("Missing uppercase letters.")
        if not re.search(r'[a-z]', self.password):
            weaknesses.append("Missing lowercase letters.")
        if not re.search(r'[0-9]', self.password):
            weaknesses.append("Missing numbers.")
        if not re.search(r'[^a-zA-Z0-9]', self.password):
            weaknesses.append("Missing special symbols.")
        if self.password.lower() in COMMON_WEAK_PASSWORDS:
            weaknesses.append("Matches a known common weak password.")
        if re.search(r'(.)\1{2,}', self.password):
            weaknesses.append("Contains repeated character sequences.")
            
        return weaknesses

    def analyze(self) -> dict:
        entropy = self.calculate_entropy()
        weaknesses = self.check_weaknesses()

        # Categorize strength based on entropy bits
        if entropy < 28:
            strength = "Very Weak"
        elif entropy < 36:
            strength = "Weak"
        elif entropy < 60:
            strength = "Reasonable"
        elif entropy < 128:
            strength = "Strong"
        else:
            strength = "Very Strong"

        return {
            "length": self.length,
            "entropy": entropy,
            "strength": strength,
            "weaknesses": weaknesses
        }