from app.bll.strategies.i_output_strategy import IOutputStrategy

class ConsoleStrategy(IOutputStrategy):
    def output(self, message: str):
        print(f"[CONSOLE LOG]: {message}")