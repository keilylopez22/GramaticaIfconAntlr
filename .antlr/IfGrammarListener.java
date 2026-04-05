// Generated from c:/Users/Keilyta/Desktop/u 2026/Compiladores/Programas/Gramatica con ANTLR/IfGrammar.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.tree.ParseTreeListener;

/**
 * This interface defines a complete listener for a parse tree produced by
 * {@link IfGrammarParser}.
 */
public interface IfGrammarListener extends ParseTreeListener {
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#program}.
	 * @param ctx the parse tree
	 */
	void enterProgram(IfGrammarParser.ProgramContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#program}.
	 * @param ctx the parse tree
	 */
	void exitProgram(IfGrammarParser.ProgramContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#statement}.
	 * @param ctx the parse tree
	 */
	void enterStatement(IfGrammarParser.StatementContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#statement}.
	 * @param ctx the parse tree
	 */
	void exitStatement(IfGrammarParser.StatementContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#ifStmt}.
	 * @param ctx the parse tree
	 */
	void enterIfStmt(IfGrammarParser.IfStmtContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#ifStmt}.
	 * @param ctx the parse tree
	 */
	void exitIfStmt(IfGrammarParser.IfStmtContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#block}.
	 * @param ctx the parse tree
	 */
	void enterBlock(IfGrammarParser.BlockContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#block}.
	 * @param ctx the parse tree
	 */
	void exitBlock(IfGrammarParser.BlockContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#condition}.
	 * @param ctx the parse tree
	 */
	void enterCondition(IfGrammarParser.ConditionContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#condition}.
	 * @param ctx the parse tree
	 */
	void exitCondition(IfGrammarParser.ConditionContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#expr}.
	 * @param ctx the parse tree
	 */
	void enterExpr(IfGrammarParser.ExprContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#expr}.
	 * @param ctx the parse tree
	 */
	void exitExpr(IfGrammarParser.ExprContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#relOp}.
	 * @param ctx the parse tree
	 */
	void enterRelOp(IfGrammarParser.RelOpContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#relOp}.
	 * @param ctx the parse tree
	 */
	void exitRelOp(IfGrammarParser.RelOpContext ctx);
}