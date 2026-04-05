# Generated from IfGrammar.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .IfGrammarParser import IfGrammarParser
else:
    from IfGrammarParser import IfGrammarParser

# This class defines a complete listener for a parse tree produced by IfGrammarParser.
class IfGrammarListener(ParseTreeListener):

    # Enter a parse tree produced by IfGrammarParser#program.
    def enterProgram(self, ctx:IfGrammarParser.ProgramContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#program.
    def exitProgram(self, ctx:IfGrammarParser.ProgramContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#statement.
    def enterStatement(self, ctx:IfGrammarParser.StatementContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#statement.
    def exitStatement(self, ctx:IfGrammarParser.StatementContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#ifStmt.
    def enterIfStmt(self, ctx:IfGrammarParser.IfStmtContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#ifStmt.
    def exitIfStmt(self, ctx:IfGrammarParser.IfStmtContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#block.
    def enterBlock(self, ctx:IfGrammarParser.BlockContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#block.
    def exitBlock(self, ctx:IfGrammarParser.BlockContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#condition.
    def enterCondition(self, ctx:IfGrammarParser.ConditionContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#condition.
    def exitCondition(self, ctx:IfGrammarParser.ConditionContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#expr.
    def enterExpr(self, ctx:IfGrammarParser.ExprContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#expr.
    def exitExpr(self, ctx:IfGrammarParser.ExprContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#relOp.
    def enterRelOp(self, ctx:IfGrammarParser.RelOpContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#relOp.
    def exitRelOp(self, ctx:IfGrammarParser.RelOpContext):
        pass



del IfGrammarParser