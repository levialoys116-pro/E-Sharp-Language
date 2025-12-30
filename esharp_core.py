import re
import sys

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value
    def __repr__(self):
        return f"Token({self.type}, {self.value})"

class Lexer:
    TOKEN_TYPES = [
        ('KEYWORD', r'\b(func|let|if|else|while|for|return|import|class|print)\b'),
        ('NUMBER', r'\d+(\.\d+)?'),
        ('STRING', r'"[^"]*"|\'[^\']*\''),
        ('IDENTIFIER', r'[a-zA-Z_][a-zA-Z0-9_]*'),
        ('OPERATOR', r'[+\-*/=<>!]+'),
        ('LPAREN', r'\('),
        ('RPAREN', r'\)'),
        ('LBRACE', r'\{'),
        ('RBRACE', r'\}'),
        ('COMMA', r','),
        ('DOT', r'\.'),
        ('NEWLINE', r'\n'),
        ('SKIP', r'[ \t]+'),
        ('COMMENT', r'#.*'),
    ]

    def __init__(self, code):
        self.code = code
        self.tokens = []

    def tokenize(self):
        pos = 0
        while pos < len(self.code):
            match = None
            for token_type, pattern in self.TOKEN_TYPES:
                regex = re.compile(pattern)
                match = regex.match(self.code, pos)
                if match:
                    if token_type not in ['SKIP', 'COMMENT']:
                        value = match.group(0)
                        self.tokens.append(Token(token_type, value))
                    pos = match.end(0)
                    break
            if not match:
                raise SyntaxError(f"Caractère illégal à la position {pos}: {self.code[pos]}")
        return self.tokens

class ASTNode:
    pass

class BinOpNode(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class VarAssignNode(ASTNode):
    def __init__(self, name, value):
        self.name = name
        self.value = value

class FunctionNode(ASTNode):
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current_token(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def eat(self, token_type):
        if self.current_token() and self.current_token().type == token_type:
            token = self.current_token()
            self.pos += 1
            return token
        return None

    def parse(self):
        nodes = []
        while self.pos < len(self.tokens):
            if self.current_token().type == 'NEWLINE':
                self.pos += 1
                continue
            nodes.append(self.statement())
        return nodes

    def statement(self):
        token = self.current_token()
        if token.type == 'KEYWORD':
            if token.value == 'print':
                self.eat('KEYWORD')
                self.eat('LPAREN')
                expr = self.expression()
                self.eat('RPAREN')
                return ('PRINT', expr)
            elif token.value == 'let':
                self.eat('KEYWORD')
                name = self.eat('IDENTIFIER').value
                self.eat('OPERATOR') # '='
                value = self.expression()
                return ('ASSIGN', name, value)
        return self.expression()

    def expression(self):
        # Implémentation simplifiée pour l'exemple
        left = self.eat('IDENTIFIER') or self.eat('NUMBER') or self.eat('STRING')
        if self.current_token() and self.current_token().type == 'OPERATOR':
            op = self.eat('OPERATOR').value
            right = self.expression()
            return ('BINOP', left, op, right)
        return left

# Intégration dans l'interpréteur
import threading
import time

class ESharpGigaRuntime:
    def __init__(self):
        self.env = {
            "__version__": "3.0.0-MASTER",
            "__author__": "Manus AI",
            "math": __import__("math"),
            "os": __import__("os"),
            "sys": __import__("sys"),
            "threading": threading,
            "time": time
        }
        self.functions = {}
        self.classes = {}

    def spawn_thread(self, func_name, *args):
        if func_name in self.functions:
            t = threading.Thread(target=self.functions[func_name], args=args)
            t.start()
            return t
        return None

    def execute(self, nodes):
        results = []
        for node in nodes:
            try:
                results.append(self.eval(node))
            except Exception as e:
                print(f"Runtime Error: {e}")
        return results

    def eval(self, node):
        if node is None: return None
        if isinstance(node, Token):
            if node.type == 'NUMBER': 
                return float(node.value) if '.' in node.value else int(node.value)
            if node.type == 'STRING': return node.value.strip('"').strip("'")
            if node.type == 'IDENTIFIER': 
                if node.value in self.env: return self.env[node.value]
                if node.value in self.functions: return self.functions[node.value]
                return f"Undefined: {node.value}"
        
        if isinstance(node, tuple):
            tag = node[0]
            if tag == 'PRINT':
                val = self.eval(node[1])
                print(val)
                return val
            if tag == 'ASSIGN':
                val = self.eval(node[2])
                self.env[node[1]] = val
                return val
            if tag == 'BINOP':
                left = self.eval(node[1])
                right = self.eval(node[3])
                op = node[2]
                try:
                    if op == '+': return left + right
                    if op == '-': return left - right
                    if op == '*': return left * right
                    if op == '/': return left / right
                    if op == '==': return left == right
                    if op == '>': return left > right
                    if op == '<': return left < right
                except: return f"Operation Error: {left} {op} {right}"
            
            if tag == 'IMPORT':
                module_name = node[1]
                try:
                    self.env[module_name] = __import__(module_name)
                    return f"Module {module_name} imported"
                except ImportError:
                    return f"Import Error: {module_name}"
        return node
