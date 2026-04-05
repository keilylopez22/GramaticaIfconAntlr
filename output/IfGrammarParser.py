# Generated from IfGrammar.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,20,89,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,1,0,4,0,16,8,0,11,0,12,0,17,1,0,1,0,1,1,1,1,1,1,3,1,25,8,1,3,1,
        27,8,1,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,5,2,40,8,2,10,
        2,12,2,43,9,2,1,2,1,2,1,2,1,2,3,2,49,8,2,1,3,1,3,3,3,53,8,3,1,3,
        4,3,56,8,3,11,3,12,3,57,1,3,1,3,3,3,62,8,3,1,4,1,4,1,4,1,4,3,4,68,
        8,4,1,5,1,5,1,5,1,5,3,5,74,8,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,82,8,
        5,10,5,12,5,85,9,5,1,6,1,6,1,6,0,1,10,7,0,2,4,6,8,10,12,0,1,1,0,
        6,11,94,0,15,1,0,0,0,2,26,1,0,0,0,4,28,1,0,0,0,6,50,1,0,0,0,8,63,
        1,0,0,0,10,73,1,0,0,0,12,86,1,0,0,0,14,16,3,2,1,0,15,14,1,0,0,0,
        16,17,1,0,0,0,17,15,1,0,0,0,17,18,1,0,0,0,18,19,1,0,0,0,19,20,5,
        0,0,1,20,1,1,0,0,0,21,27,3,4,2,0,22,24,5,18,0,0,23,25,5,19,0,0,24,
        23,1,0,0,0,24,25,1,0,0,0,25,27,1,0,0,0,26,21,1,0,0,0,26,22,1,0,0,
        0,27,3,1,0,0,0,28,29,5,1,0,0,29,30,3,8,4,0,30,31,5,14,0,0,31,32,
        5,19,0,0,32,41,3,6,3,0,33,34,5,2,0,0,34,35,3,8,4,0,35,36,5,14,0,
        0,36,37,5,19,0,0,37,38,3,6,3,0,38,40,1,0,0,0,39,33,1,0,0,0,40,43,
        1,0,0,0,41,39,1,0,0,0,41,42,1,0,0,0,42,48,1,0,0,0,43,41,1,0,0,0,
        44,45,5,3,0,0,45,46,5,14,0,0,46,47,5,19,0,0,47,49,3,6,3,0,48,44,
        1,0,0,0,48,49,1,0,0,0,49,5,1,0,0,0,50,52,5,4,0,0,51,53,5,19,0,0,
        52,51,1,0,0,0,52,53,1,0,0,0,53,55,1,0,0,0,54,56,3,2,1,0,55,54,1,
        0,0,0,56,57,1,0,0,0,57,55,1,0,0,0,57,58,1,0,0,0,58,59,1,0,0,0,59,
        61,5,5,0,0,60,62,5,19,0,0,61,60,1,0,0,0,61,62,1,0,0,0,62,7,1,0,0,
        0,63,67,3,10,5,0,64,65,3,12,6,0,65,66,3,10,5,0,66,68,1,0,0,0,67,
        64,1,0,0,0,67,68,1,0,0,0,68,9,1,0,0,0,69,70,6,5,-1,0,70,74,5,15,
        0,0,71,74,5,16,0,0,72,74,5,17,0,0,73,69,1,0,0,0,73,71,1,0,0,0,73,
        72,1,0,0,0,74,83,1,0,0,0,75,76,10,2,0,0,76,77,5,12,0,0,77,82,3,10,
        5,3,78,79,10,1,0,0,79,80,5,13,0,0,80,82,3,10,5,2,81,75,1,0,0,0,81,
        78,1,0,0,0,82,85,1,0,0,0,83,81,1,0,0,0,83,84,1,0,0,0,84,11,1,0,0,
        0,85,83,1,0,0,0,86,87,7,0,0,0,87,13,1,0,0,0,12,17,24,26,41,48,52,
        57,61,67,73,81,83
    ]

class IfGrammarParser ( Parser ):

    grammarFileName = "IfGrammar.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'if'", "'elif'", "'else'", "'INDENT'", 
                     "'DEDENT'", "'=='", "'!='", "'<='", "'>='", "'<'", 
                     "'>'", "'+'", "'-'", "':'" ]

    symbolicNames = [ "<INVALID>", "IF", "ELIF", "ELSE", "INDENT", "DEDENT", 
                      "EQ", "NEQ", "LE", "GE", "LT", "GT", "PLUS", "MINUS", 
                      "COLON", "ID", "NUMBER", "STRING", "COMMENT", "NEWLINE", 
                      "WS" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_ifStmt = 2
    RULE_block = 3
    RULE_condition = 4
    RULE_expr = 5
    RULE_relOp = 6

    ruleNames =  [ "program", "statement", "ifStmt", "block", "condition", 
                   "expr", "relOp" ]

    EOF = Token.EOF
    IF=1
    ELIF=2
    ELSE=3
    INDENT=4
    DEDENT=5
    EQ=6
    NEQ=7
    LE=8
    GE=9
    LT=10
    GT=11
    PLUS=12
    MINUS=13
    COLON=14
    ID=15
    NUMBER=16
    STRING=17
    COMMENT=18
    NEWLINE=19
    WS=20

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(IfGrammarParser.EOF, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.StatementContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.StatementContext,i)


        def getRuleIndex(self):
            return IfGrammarParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = IfGrammarParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 15 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 14
                self.statement()
                self.state = 17 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==1 or _la==18):
                    break

            self.state = 19
            self.match(IfGrammarParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ifStmt(self):
            return self.getTypedRuleContext(IfGrammarParser.IfStmtContext,0)


        def COMMENT(self):
            return self.getToken(IfGrammarParser.COMMENT, 0)

        def NEWLINE(self):
            return self.getToken(IfGrammarParser.NEWLINE, 0)

        def getRuleIndex(self):
            return IfGrammarParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = IfGrammarParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        self._la = 0 # Token type
        try:
            self.state = 26
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 21
                self.ifStmt()
                pass
            elif token in [18]:
                self.enterOuterAlt(localctx, 2)
                self.state = 22
                self.match(IfGrammarParser.COMMENT)
                self.state = 24
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==19:
                    self.state = 23
                    self.match(IfGrammarParser.NEWLINE)


                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(IfGrammarParser.IF, 0)

        def condition(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ConditionContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ConditionContext,i)


        def COLON(self, i:int=None):
            if i is None:
                return self.getTokens(IfGrammarParser.COLON)
            else:
                return self.getToken(IfGrammarParser.COLON, i)

        def NEWLINE(self, i:int=None):
            if i is None:
                return self.getTokens(IfGrammarParser.NEWLINE)
            else:
                return self.getToken(IfGrammarParser.NEWLINE, i)

        def block(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.BlockContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.BlockContext,i)


        def ELIF(self, i:int=None):
            if i is None:
                return self.getTokens(IfGrammarParser.ELIF)
            else:
                return self.getToken(IfGrammarParser.ELIF, i)

        def ELSE(self):
            return self.getToken(IfGrammarParser.ELSE, 0)

        def getRuleIndex(self):
            return IfGrammarParser.RULE_ifStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfStmt" ):
                listener.enterIfStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfStmt" ):
                listener.exitIfStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStmt" ):
                return visitor.visitIfStmt(self)
            else:
                return visitor.visitChildren(self)




    def ifStmt(self):

        localctx = IfGrammarParser.IfStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_ifStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 28
            self.match(IfGrammarParser.IF)
            self.state = 29
            self.condition()
            self.state = 30
            self.match(IfGrammarParser.COLON)
            self.state = 31
            self.match(IfGrammarParser.NEWLINE)
            self.state = 32
            self.block()
            self.state = 41
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 33
                self.match(IfGrammarParser.ELIF)
                self.state = 34
                self.condition()
                self.state = 35
                self.match(IfGrammarParser.COLON)
                self.state = 36
                self.match(IfGrammarParser.NEWLINE)
                self.state = 37
                self.block()
                self.state = 43
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 48
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==3:
                self.state = 44
                self.match(IfGrammarParser.ELSE)
                self.state = 45
                self.match(IfGrammarParser.COLON)
                self.state = 46
                self.match(IfGrammarParser.NEWLINE)
                self.state = 47
                self.block()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INDENT(self):
            return self.getToken(IfGrammarParser.INDENT, 0)

        def DEDENT(self):
            return self.getToken(IfGrammarParser.DEDENT, 0)

        def NEWLINE(self, i:int=None):
            if i is None:
                return self.getTokens(IfGrammarParser.NEWLINE)
            else:
                return self.getToken(IfGrammarParser.NEWLINE, i)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.StatementContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.StatementContext,i)


        def getRuleIndex(self):
            return IfGrammarParser.RULE_block

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBlock" ):
                listener.enterBlock(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBlock" ):
                listener.exitBlock(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




    def block(self):

        localctx = IfGrammarParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 50
            self.match(IfGrammarParser.INDENT)
            self.state = 52
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 51
                self.match(IfGrammarParser.NEWLINE)


            self.state = 55 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 54
                self.statement()
                self.state = 57 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==1 or _la==18):
                    break

            self.state = 59
            self.match(IfGrammarParser.DEDENT)
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 60
                self.match(IfGrammarParser.NEWLINE)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ExprContext,i)


        def relOp(self):
            return self.getTypedRuleContext(IfGrammarParser.RelOpContext,0)


        def getRuleIndex(self):
            return IfGrammarParser.RULE_condition

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCondition" ):
                listener.enterCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCondition" ):
                listener.exitCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondition" ):
                return visitor.visitCondition(self)
            else:
                return visitor.visitChildren(self)




    def condition(self):

        localctx = IfGrammarParser.ConditionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_condition)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 63
            self.expr(0)
            self.state = 67
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4032) != 0):
                self.state = 64
                self.relOp()
                self.state = 65
                self.expr(0)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(IfGrammarParser.ID, 0)

        def NUMBER(self):
            return self.getToken(IfGrammarParser.NUMBER, 0)

        def STRING(self):
            return self.getToken(IfGrammarParser.STRING, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ExprContext,i)


        def PLUS(self):
            return self.getToken(IfGrammarParser.PLUS, 0)

        def MINUS(self):
            return self.getToken(IfGrammarParser.MINUS, 0)

        def getRuleIndex(self):
            return IfGrammarParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = IfGrammarParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 10
        self.enterRecursionRule(localctx, 10, self.RULE_expr, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [15]:
                self.state = 70
                self.match(IfGrammarParser.ID)
                pass
            elif token in [16]:
                self.state = 71
                self.match(IfGrammarParser.NUMBER)
                pass
            elif token in [17]:
                self.state = 72
                self.match(IfGrammarParser.STRING)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 83
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,11,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 81
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                    if la_ == 1:
                        localctx = IfGrammarParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 75
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 76
                        self.match(IfGrammarParser.PLUS)
                        self.state = 77
                        self.expr(3)
                        pass

                    elif la_ == 2:
                        localctx = IfGrammarParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 78
                        if not self.precpred(self._ctx, 1):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                        self.state = 79
                        self.match(IfGrammarParser.MINUS)
                        self.state = 80
                        self.expr(2)
                        pass

             
                self.state = 85
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,11,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class RelOpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EQ(self):
            return self.getToken(IfGrammarParser.EQ, 0)

        def NEQ(self):
            return self.getToken(IfGrammarParser.NEQ, 0)

        def LT(self):
            return self.getToken(IfGrammarParser.LT, 0)

        def GT(self):
            return self.getToken(IfGrammarParser.GT, 0)

        def LE(self):
            return self.getToken(IfGrammarParser.LE, 0)

        def GE(self):
            return self.getToken(IfGrammarParser.GE, 0)

        def getRuleIndex(self):
            return IfGrammarParser.RULE_relOp

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRelOp" ):
                listener.enterRelOp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRelOp" ):
                listener.exitRelOp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelOp" ):
                return visitor.visitRelOp(self)
            else:
                return visitor.visitChildren(self)




    def relOp(self):

        localctx = IfGrammarParser.RelOpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_relOp)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 86
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 4032) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[5] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 2)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 1)
         




