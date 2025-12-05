
from typing import List, Tuple, Union


Formula = Union[str, Tuple[str, 'Formula'], Tuple[str, 'Formula', 'Formula']]

class TableauAnalitico:
    """Implementa o método de tableau analítico para verificar validade de fórmulas lógicas."""

    def verificar_validade(self, formula: str) -> Tuple[bool, List[List[str]]]:
        """Verifica se uma fórmula é válida usando tableau analítico."""
        formula_parsed = self._parse_formula(formula)
        negacao = ('¬', formula_parsed)  # Negação da fórmula para teste de validade
        tableau = [[negacao]]

        while True:
            mudou = False
            for i, branch in enumerate(tableau):
                if self._branch_fechada(branch):
                    continue

                nova_branch = self._aplicar_regras_alpha(branch.copy())
                if nova_branch != branch:
                    tableau[i] = nova_branch
                    mudou = True
                    break

                novas_branches = self._aplicar_regras_beta(branch)
                if novas_branches:
                    tableau = tableau[:i] + novas_branches + tableau[i+1:]
                    mudou = True
                    break

            if not mudou:
                break

        todas_fechadas = all(self._branch_fechada(branch) for branch in tableau)
        return todas_fechadas, tableau

    def _parse_formula(self, formula: str) -> Formula:
        formula = formula.replace(' ', '')

        if formula.startswith('¬') or formula.startswith('~'):
            return ('¬', self._parse_formula(formula[1:]))

        if formula.startswith('(') and formula.endswith(')'):
            count = 0
            for i, char in enumerate(formula):
                if char == '(':
                    count += 1
                elif char == ')':
                    count -= 1
                    if count == 0 and i < len(formula) - 1:
                        break
            else:
                formula = formula[1:-1]

        operadores = ['↔', '<->', '->', '→', '∨', '|', '∧', '&']

        for op in operadores:
            if op in formula:
                balance = 0
                for i, char in enumerate(formula):
                    if char == '(':
                        balance += 1
                    elif char == ')':
                        balance -= 1
                    elif balance == 0 and formula[i:i+len(op)] == op:
                        esquerda = self._parse_formula(formula[:i])
                        direita = self._parse_formula(formula[i+len(op):])
                        return (op, esquerda, direita)

        return formula

    def _aplicar_regras_alpha(self, branch: List[Formula]) -> List[Formula]:
        """Aplica regras alpha: decomposição em uma única branch."""
        for formula in branch:
            if isinstance(formula, tuple):
                if len(formula) == 2 and formula[0] == '¬':
                    if isinstance(formula[1], tuple) and len(formula[1]) == 2 and formula[1][0] == '¬':
                        branch.remove(formula)
                        branch.append(formula[1][1])
                        return branch

                    elif isinstance(formula[1], tuple) and len(formula[1]) == 3 and formula[1][0] in ['->', '→']:
                        A, B = formula[1][1], formula[1][2]
                        branch.remove(formula)
                        branch.append(('∧', A, ('¬', B)))
                        return branch

                    elif isinstance(formula[1], tuple) and len(formula[1]) == 3 and formula[1][0] in ['∧', '&']:
                        A, B = formula[1][1], formula[1][2]
                        branch.remove(formula)
                        branch.append(('∨', ('¬', A), ('¬', B)))
                        return branch

                    elif isinstance(formula[1], tuple) and len(formula[1]) == 3 and formula[1][0] in ['∨', '|']:
                        A, B = formula[1][1], formula[1][2]
                        branch.remove(formula)
                        branch.append(('∧', ('¬', A), ('¬', B)))
                        return branch

                elif len(formula) == 3:
                    if formula[0] in ['->', '→']:
                        A, B = formula[1], formula[2]
                        branch.remove(formula)
                        branch.append(('∨', ('¬', A), B))
                        return branch

                    elif formula[0] in ['∧', '&']:
                        A, B = formula[1], formula[2]
                        branch.remove(formula)
                        branch.extend([A, B])
                        return branch

                    elif formula[0] in ['∧', '&']:
                        if (isinstance(formula[1], tuple) and len(formula[1]) == 2 and formula[1][0] == '¬' and
                            isinstance(formula[2], tuple) and len(formula[2]) == 2 and formula[2][0] == '¬'):
                            A, B = formula[1][1], formula[2][1]
                            branch.remove(formula)
                            branch.extend([('¬', A), ('¬', B)])
                            return branch

        return branch

    def _aplicar_regras_beta(self, branch: List[Formula]) -> List[List[Formula]]:
        """Aplica regras beta: decomposição em duas branches."""
        for formula in branch:
            if isinstance(formula, tuple) and len(formula) == 3:
                if formula[0] in ['∨', '|']:
                    A, B = formula[1], formula[2]
                    branch_A = branch.copy()
                    branch_B = branch.copy()
                    branch_A.remove(formula)
                    branch_B.remove(formula)
                    branch_A.append(A)
                    branch_B.append(B)
                    return [branch_A, branch_B]

                elif formula[0] == '¬' and isinstance(formula[1], tuple) and len(formula[1]) == 3 and formula[1][0] in ['∧', '&']:
                    A, B = formula[1][1], formula[1][2]
                    branch_A = branch.copy()
                    branch_B = branch.copy()
                    branch_A.remove(formula)
                    branch_B.remove(formula)
                    branch_A.append(('¬', A))
                    branch_B.append(('¬', B))
                    return [branch_A, branch_B]

        return []

    def _branch_fechada(self, branch: List[Formula]) -> bool:
        atomos = set()
        negacoes = set()

        for formula in branch:
            if isinstance(formula, str):
                if formula in negacoes:
                    return True
                atomos.add(formula)
            elif isinstance(formula, tuple) and len(formula) == 2 and formula[0] == '¬':
                atomo = formula[1]
                if isinstance(atomo, str):
                    if atomo in atomos:
                        return True
                    negacoes.add(atomo)

        return False






def main():
    """Executa testes de validação do tableau analítico."""
    print("=== TABLEAU ANALÍTICO ===")

    tableau = TableauAnalitico()

    testes = [
        ("A->A", "VÁLIDA"),
        ("A∨¬A", "VÁLIDA"),
        ("A->B", "INVÁLIDA"),
        ("A∧¬A", "INVÁLIDA"),
    ]

    for formula, esperado in testes:
        valida, _ = tableau.verificar_validade(formula)
        resultado = "VÁLIDA" if valida else "INVÁLIDA"
        status = "✓" if resultado == esperado else "✗"
        print(f"{status} {formula}: {resultado}")


if __name__ == "__main__":
    main()
