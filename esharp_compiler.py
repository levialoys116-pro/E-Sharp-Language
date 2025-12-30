import os

class ESharpCompiler:
    def __init__(self, source_file):
        self.source_file = source_file
        self.output_file = source_file.replace(".es", ".py")

    def compile(self):
        print(f"Compiling {self.source_file} to {self.output_file}...")
        with open(self.source_file, 'r') as f:
            code = f.read()

        # Transpilation simple : E# -> Python Optimisé
        # Dans une version réelle, cela ferait des optimisations de bas niveau
        header = "import sys\nimport math\nfrom esharp_stdlib import *\n\n"
        
        # Remplacement des mots-clés E# par Python
        compiled_code = code.replace("let ", "")
        compiled_code = compiled_code.replace("func ", "def ")
        compiled_code = compiled_code.replace("print(", "print(")
        
        with open(self.output_file, 'w') as f:
            f.write(header + compiled_code)
        
        print("Compilation finished. Run with 'python3 " + self.output_file + "'")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        compiler = ESharpCompiler(sys.argv[1])
        compiler.compile()
