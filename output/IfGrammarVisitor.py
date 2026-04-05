# Generated from IfGrammar.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .IfGrammarParser import IfGrammarParser
else:
    from IfGrammarParser import IfGrammarParser

# This class defines a complete generic visitor for a parse tree produced by IfGrammarParser.

class IfGrammarVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by IfGrammarParser#program.
    def visitProgram(self, ctx:IfGrammarParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#statement.
    def visitStatement(self, ctx:IfGrammarParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#ifStmt.
    def visitIfStmt(self, ctx:IfGrammarParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#block.
    def visitBlock(self, ctx:IfGrammarParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#condition.
    def visitCondition(self, ctx:IfGrammarParser.ConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#expr.
    def visitExpr(self, ctx:IfGrammarParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#relOp.
    def visitRelOp(self, ctx:IfGrammarParser.RelOpContext):
        return self.visitChildren(ctx)



del IfGrammarParser