class ReportGenerator:
    @staticmethod
    def estimate_crack_time(entropy: float) -> str:
        if entropy == 0:
            return "Instant"
        
        combinations = 2 ** entropy
        guesses_per_sec = 10_000_000_000  # 10 Billion guesses/sec
        seconds = combinations / guesses_per_sec

        if seconds < 1:
            return "Instantaneous"
        elif seconds < 60:
            return f"{int(seconds)} seconds"
        elif seconds < 3600:
            return f"{int(seconds // 60)} minutes"
        elif seconds < 86400:
            return f"{int(seconds // 3600)} hours"
        elif seconds < 31536000:
            return f"{int(seconds // 86400)} days"
        elif seconds < 31536000 * 1000:
            return f"{int(seconds // 31536000)} years"
        else:
            return "Centuries"

    @classmethod
    def generate_summary(cls, analysis: dict) -> str:
        crack_time = cls.estimate_crack_time(analysis["entropy"])
        
        summary = f"--- PASSWORD ANALYSIS REPORT ---\n"
        summary += f"Strength Rating : {analysis['strength']}\n"
        summary += f"Entropy         : {analysis['entropy']} bits\n"
        summary += f"Est. Crack Time : {crack_time}\n"
        
        if analysis["weaknesses"]:
            summary += "\nIdentified Weaknesses:\n"
            for item in analysis["weaknesses"]:
                summary += f" - {item}\n"
        else:
            summary += "\nNo structural weaknesses found!\n"

        return summary