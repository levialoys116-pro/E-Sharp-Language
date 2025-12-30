import sys
import re
import os

class ESharpInterpreter:
    def __init__(self):
        self.variables = {}
        self.functions = {}

    def run(self, code):
        lines = code.split('\n')
        for line in lines:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            self.execute_line(line)

    def execute_line(self, line):
        # Gestion des imports
        if line.startswith('import '):
            module_name = line[7:].strip()
            self.import_module(module_name)
            return

        # Gestion simple du print
        if line.startswith('print(') and line.endswith(')'):
            content = line[6:-1]
            try:
                # On essaie d'évaluer l'expression dans le contexte des variables
                result = eval(content, {"__builtins__": None}, self.variables)
                print(result)
            except Exception as e:
                # Si c'est une chaîne brute sans guillemets (cas simple)
                if content in self.variables:
                    print(self.variables[content])
                else:
                    print(content.strip('"').strip("'"))
            return
        
        # Gestion de l'assignation
        if '=' in line and not any(x in line for x in ['==', '!=', '<=', '>=']):
            parts = line.split('=', 1)
            var_name = parts[0].strip()
            value_expr = parts[1].strip()
            
            try:
                # Support pour les appels de méthodes et calculs
                self.variables[var_name] = eval(value_expr, {"__builtins__": __builtins__}, self.variables)
            except Exception as e:
                self.variables[var_name] = value_expr
            return

        # Exécution d'expressions directes (appels de fonctions, etc.)
        try:
            eval(line, {"__builtins__": __builtins__}, self.variables)
        except Exception as e:
            pass

    def import_module(self, module_name):
        try:
            # Permet d'importer des modules Python directement
            self.variables[module_name] = __import__(module_name)
        except ImportError:
            print(f"Error: Module {module_name} not found")

if __name__ == "__main__":
    interpreter = ESharpInterpreter()
    # Ajout du répertoire courant au path pour les imports
    sys.path.append(os.getcwd())
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "-c":
            if len(sys.argv) > 2:
                interpreter.run(sys.argv[2])
        else:
            with open(sys.argv[1], 'r') as f:
                interpreter.run(f.read())
    else:
        print("E# Interpreter v1.0")
        while True:
            try:
                code = input("E#> ")
                if code.lower() in ['exit', 'quit']:
                    break
                interpreter.run(code)
            except EOFError:
                break
