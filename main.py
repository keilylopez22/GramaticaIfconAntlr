import sys
from antlr4 import CommonTokenStream, FileStream
from output.IfGrammarLexer import IfGrammarLexer
from output.IfGrammarParser import IfGrammarParser

def main():
    input_file = "input.txt"
    input_stream = FileStream(input_file, encoding="utf-8")

    lexer = IfGrammarLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = IfGrammarParser(stream)

    tree = parser.program()

    if parser.getNumberOfSyntaxErrors() > 0:
        print(f"Se encontraron {parser.getNumberOfSyntaxErrors()} error(es) de sintaxis.")
        sys.exit(1)

    print("Árbol de parseo:")
    print(tree.toStringTree(recog=parser))

if __name__ == "__main__":
    main()
