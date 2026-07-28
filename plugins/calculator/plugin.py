import ast
import operator

from core.logger import Logger


class CalculatorPlugin:

    name = "calculator"

    description = "Efectueaza calcule matematice"

    _OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def __init__(self):
        self.logger = Logger()

    def _evaluate(self, node):

        if isinstance(node, ast.Expression):
            return self._evaluate(node.body)

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError("Valoare invalida in expresie.")

        if isinstance(node, ast.BinOp) and type(node.op) in self._OPERATORS:
            left = self._evaluate(node.left)
            right = self._evaluate(node.right)
            return self._OPERATORS[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp) and type(node.op) in self._OPERATORS:
            return self._OPERATORS[type(node.op)](self._evaluate(node.operand))

        raise ValueError("Expresie matematica nepermisa.")

    def run(self, data):

        try:
            tree = ast.parse(data, mode="eval")
            result = self._evaluate(tree)

            return f"Rezultatul este {result}"

        except ZeroDivisionError:
            self.logger.log(f"Calculator: impartire la zero pentru '{data}'")
            return "Nu pot imparti la zero."

        except (SyntaxError, ValueError, TypeError, KeyError) as e:
            self.logger.log(f"Calculator: expresie invalida '{data}': {e}")
            return "Nu am putut efectua calculul. Expresia nu este valida."