class StepLogger:
    _logs = []

    @staticmethod
    def log(message: str):
        StepLogger._logs.append(message)
        print(f"{message}")

    @staticmethod
    def header(title: str):
        header_text = f"\n{'=' * 40}\n{title.center(40)}\n{'=' * 40}"
        StepLogger._logs.append(header_text)
        print(header_text)

    @staticmethod
    def clear():
        StepLogger._logs = []

    @staticmethod
    def get_logs():
        return StepLogger._logs
