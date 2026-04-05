// Generated from c:/Users/Keilyta/Desktop/u 2026/Compiladores/Programas/Gramatica con ANTLR/IfGrammar.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.Lexer;
import org.antlr.v4.runtime.CharStream;
import org.antlr.v4.runtime.Token;
import org.antlr.v4.runtime.TokenStream;
import org.antlr.v4.runtime.*;
import org.antlr.v4.runtime.atn.*;
import org.antlr.v4.runtime.dfa.DFA;
import org.antlr.v4.runtime.misc.*;

@SuppressWarnings({"all", "warnings", "unchecked", "unused", "cast", "CheckReturnValue", "this-escape"})
public class IfGrammarLexer extends Lexer {
	static { RuntimeMetaData.checkVersion("4.13.1", RuntimeMetaData.VERSION); }

	protected static final DFA[] _decisionToDFA;
	protected static final PredictionContextCache _sharedContextCache =
		new PredictionContextCache();
	public static final int
		IF=1, ELIF=2, ELSE=3, INDENT=4, DEDENT=5, EQ=6, NEQ=7, LE=8, GE=9, LT=10, 
		GT=11, PLUS=12, MINUS=13, COLON=14, ID=15, NUMBER=16, STRING=17, COMMENT=18, 
		NEWLINE=19, WS=20;
	public static String[] channelNames = {
		"DEFAULT_TOKEN_CHANNEL", "HIDDEN"
	};

	public static String[] modeNames = {
		"DEFAULT_MODE"
	};

	private static String[] makeRuleNames() {
		return new String[] {
			"IF", "ELIF", "ELSE", "INDENT", "DEDENT", "EQ", "NEQ", "LE", "GE", "LT", 
			"GT", "PLUS", "MINUS", "COLON", "ID", "NUMBER", "STRING", "COMMENT", 
			"NEWLINE", "WS"
		};
	}
	public static final String[] ruleNames = makeRuleNames();

	private static String[] makeLiteralNames() {
		return new String[] {
			null, "'if'", "'elif'", "'else'", "'INDENT'", "'DEDENT'", "'=='", "'!='", 
			"'<='", "'>='", "'<'", "'>'", "'+'", "'-'", "':'"
		};
	}
	private static final String[] _LITERAL_NAMES = makeLiteralNames();
	private static String[] makeSymbolicNames() {
		return new String[] {
			null, "IF", "ELIF", "ELSE", "INDENT", "DEDENT", "EQ", "NEQ", "LE", "GE", 
			"LT", "GT", "PLUS", "MINUS", "COLON", "ID", "NUMBER", "STRING", "COMMENT", 
			"NEWLINE", "WS"
		};
	}
	private static final String[] _SYMBOLIC_NAMES = makeSymbolicNames();
	public static final Vocabulary VOCABULARY = new VocabularyImpl(_LITERAL_NAMES, _SYMBOLIC_NAMES);

	/**
	 * @deprecated Use {@link #VOCABULARY} instead.
	 */
	@Deprecated
	public static final String[] tokenNames;
	static {
		tokenNames = new String[_SYMBOLIC_NAMES.length];
		for (int i = 0; i < tokenNames.length; i++) {
			tokenNames[i] = VOCABULARY.getLiteralName(i);
			if (tokenNames[i] == null) {
				tokenNames[i] = VOCABULARY.getSymbolicName(i);
			}

			if (tokenNames[i] == null) {
				tokenNames[i] = "<INVALID>";
			}
		}
	}

	@Override
	@Deprecated
	public String[] getTokenNames() {
		return tokenNames;
	}

	@Override

	public Vocabulary getVocabulary() {
		return VOCABULARY;
	}


	public IfGrammarLexer(CharStream input) {
		super(input);
		_interp = new LexerATNSimulator(this,_ATN,_decisionToDFA,_sharedContextCache);
	}

	@Override
	public String getGrammarFileName() { return "IfGrammar.g4"; }

	@Override
	public String[] getRuleNames() { return ruleNames; }

	@Override
	public String getSerializedATN() { return _serializedATN; }

	@Override
	public String[] getChannelNames() { return channelNames; }

	@Override
	public String[] getModeNames() { return modeNames; }

	@Override
	public ATN getATN() { return _ATN; }

	public static final String _serializedATN =
		"\u0004\u0000\u0014\u0093\u0006\uffff\uffff\u0002\u0000\u0007\u0000\u0002"+
		"\u0001\u0007\u0001\u0002\u0002\u0007\u0002\u0002\u0003\u0007\u0003\u0002"+
		"\u0004\u0007\u0004\u0002\u0005\u0007\u0005\u0002\u0006\u0007\u0006\u0002"+
		"\u0007\u0007\u0007\u0002\b\u0007\b\u0002\t\u0007\t\u0002\n\u0007\n\u0002"+
		"\u000b\u0007\u000b\u0002\f\u0007\f\u0002\r\u0007\r\u0002\u000e\u0007\u000e"+
		"\u0002\u000f\u0007\u000f\u0002\u0010\u0007\u0010\u0002\u0011\u0007\u0011"+
		"\u0002\u0012\u0007\u0012\u0002\u0013\u0007\u0013\u0001\u0000\u0001\u0000"+
		"\u0001\u0000\u0001\u0001\u0001\u0001\u0001\u0001\u0001\u0001\u0001\u0001"+
		"\u0001\u0002\u0001\u0002\u0001\u0002\u0001\u0002\u0001\u0002\u0001\u0003"+
		"\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003\u0001\u0003"+
		"\u0001\u0004\u0001\u0004\u0001\u0004\u0001\u0004\u0001\u0004\u0001\u0004"+
		"\u0001\u0004\u0001\u0005\u0001\u0005\u0001\u0005\u0001\u0006\u0001\u0006"+
		"\u0001\u0006\u0001\u0007\u0001\u0007\u0001\u0007\u0001\b\u0001\b\u0001"+
		"\b\u0001\t\u0001\t\u0001\n\u0001\n\u0001\u000b\u0001\u000b\u0001\f\u0001"+
		"\f\u0001\r\u0001\r\u0001\u000e\u0001\u000e\u0005\u000e]\b\u000e\n\u000e"+
		"\f\u000e`\t\u000e\u0001\u000f\u0004\u000fc\b\u000f\u000b\u000f\f\u000f"+
		"d\u0001\u000f\u0001\u000f\u0004\u000fi\b\u000f\u000b\u000f\f\u000fj\u0003"+
		"\u000fm\b\u000f\u0001\u0010\u0001\u0010\u0005\u0010q\b\u0010\n\u0010\f"+
		"\u0010t\t\u0010\u0001\u0010\u0001\u0010\u0001\u0010\u0005\u0010y\b\u0010"+
		"\n\u0010\f\u0010|\t\u0010\u0001\u0010\u0003\u0010\u007f\b\u0010\u0001"+
		"\u0011\u0001\u0011\u0005\u0011\u0083\b\u0011\n\u0011\f\u0011\u0086\t\u0011"+
		"\u0001\u0012\u0003\u0012\u0089\b\u0012\u0001\u0012\u0001\u0012\u0001\u0013"+
		"\u0004\u0013\u008e\b\u0013\u000b\u0013\f\u0013\u008f\u0001\u0013\u0001"+
		"\u0013\u0000\u0000\u0014\u0001\u0001\u0003\u0002\u0005\u0003\u0007\u0004"+
		"\t\u0005\u000b\u0006\r\u0007\u000f\b\u0011\t\u0013\n\u0015\u000b\u0017"+
		"\f\u0019\r\u001b\u000e\u001d\u000f\u001f\u0010!\u0011#\u0012%\u0013\'"+
		"\u0014\u0001\u0000\u0007\u0003\u0000AZ__az\u0004\u000009AZ__az\u0001\u0000"+
		"09\u0003\u0000\n\n\r\r\"\"\u0003\u0000\n\n\r\r\'\'\u0002\u0000\n\n\r\r"+
		"\u0002\u0000\t\t  \u009c\u0000\u0001\u0001\u0000\u0000\u0000\u0000\u0003"+
		"\u0001\u0000\u0000\u0000\u0000\u0005\u0001\u0000\u0000\u0000\u0000\u0007"+
		"\u0001\u0000\u0000\u0000\u0000\t\u0001\u0000\u0000\u0000\u0000\u000b\u0001"+
		"\u0000\u0000\u0000\u0000\r\u0001\u0000\u0000\u0000\u0000\u000f\u0001\u0000"+
		"\u0000\u0000\u0000\u0011\u0001\u0000\u0000\u0000\u0000\u0013\u0001\u0000"+
		"\u0000\u0000\u0000\u0015\u0001\u0000\u0000\u0000\u0000\u0017\u0001\u0000"+
		"\u0000\u0000\u0000\u0019\u0001\u0000\u0000\u0000\u0000\u001b\u0001\u0000"+
		"\u0000\u0000\u0000\u001d\u0001\u0000\u0000\u0000\u0000\u001f\u0001\u0000"+
		"\u0000\u0000\u0000!\u0001\u0000\u0000\u0000\u0000#\u0001\u0000\u0000\u0000"+
		"\u0000%\u0001\u0000\u0000\u0000\u0000\'\u0001\u0000\u0000\u0000\u0001"+
		")\u0001\u0000\u0000\u0000\u0003,\u0001\u0000\u0000\u0000\u00051\u0001"+
		"\u0000\u0000\u0000\u00076\u0001\u0000\u0000\u0000\t=\u0001\u0000\u0000"+
		"\u0000\u000bD\u0001\u0000\u0000\u0000\rG\u0001\u0000\u0000\u0000\u000f"+
		"J\u0001\u0000\u0000\u0000\u0011M\u0001\u0000\u0000\u0000\u0013P\u0001"+
		"\u0000\u0000\u0000\u0015R\u0001\u0000\u0000\u0000\u0017T\u0001\u0000\u0000"+
		"\u0000\u0019V\u0001\u0000\u0000\u0000\u001bX\u0001\u0000\u0000\u0000\u001d"+
		"Z\u0001\u0000\u0000\u0000\u001fb\u0001\u0000\u0000\u0000!~\u0001\u0000"+
		"\u0000\u0000#\u0080\u0001\u0000\u0000\u0000%\u0088\u0001\u0000\u0000\u0000"+
		"\'\u008d\u0001\u0000\u0000\u0000)*\u0005i\u0000\u0000*+\u0005f\u0000\u0000"+
		"+\u0002\u0001\u0000\u0000\u0000,-\u0005e\u0000\u0000-.\u0005l\u0000\u0000"+
		"./\u0005i\u0000\u0000/0\u0005f\u0000\u00000\u0004\u0001\u0000\u0000\u0000"+
		"12\u0005e\u0000\u000023\u0005l\u0000\u000034\u0005s\u0000\u000045\u0005"+
		"e\u0000\u00005\u0006\u0001\u0000\u0000\u000067\u0005I\u0000\u000078\u0005"+
		"N\u0000\u000089\u0005D\u0000\u00009:\u0005E\u0000\u0000:;\u0005N\u0000"+
		"\u0000;<\u0005T\u0000\u0000<\b\u0001\u0000\u0000\u0000=>\u0005D\u0000"+
		"\u0000>?\u0005E\u0000\u0000?@\u0005D\u0000\u0000@A\u0005E\u0000\u0000"+
		"AB\u0005N\u0000\u0000BC\u0005T\u0000\u0000C\n\u0001\u0000\u0000\u0000"+
		"DE\u0005=\u0000\u0000EF\u0005=\u0000\u0000F\f\u0001\u0000\u0000\u0000"+
		"GH\u0005!\u0000\u0000HI\u0005=\u0000\u0000I\u000e\u0001\u0000\u0000\u0000"+
		"JK\u0005<\u0000\u0000KL\u0005=\u0000\u0000L\u0010\u0001\u0000\u0000\u0000"+
		"MN\u0005>\u0000\u0000NO\u0005=\u0000\u0000O\u0012\u0001\u0000\u0000\u0000"+
		"PQ\u0005<\u0000\u0000Q\u0014\u0001\u0000\u0000\u0000RS\u0005>\u0000\u0000"+
		"S\u0016\u0001\u0000\u0000\u0000TU\u0005+\u0000\u0000U\u0018\u0001\u0000"+
		"\u0000\u0000VW\u0005-\u0000\u0000W\u001a\u0001\u0000\u0000\u0000XY\u0005"+
		":\u0000\u0000Y\u001c\u0001\u0000\u0000\u0000Z^\u0007\u0000\u0000\u0000"+
		"[]\u0007\u0001\u0000\u0000\\[\u0001\u0000\u0000\u0000]`\u0001\u0000\u0000"+
		"\u0000^\\\u0001\u0000\u0000\u0000^_\u0001\u0000\u0000\u0000_\u001e\u0001"+
		"\u0000\u0000\u0000`^\u0001\u0000\u0000\u0000ac\u0007\u0002\u0000\u0000"+
		"ba\u0001\u0000\u0000\u0000cd\u0001\u0000\u0000\u0000db\u0001\u0000\u0000"+
		"\u0000de\u0001\u0000\u0000\u0000el\u0001\u0000\u0000\u0000fh\u0005.\u0000"+
		"\u0000gi\u0007\u0002\u0000\u0000hg\u0001\u0000\u0000\u0000ij\u0001\u0000"+
		"\u0000\u0000jh\u0001\u0000\u0000\u0000jk\u0001\u0000\u0000\u0000km\u0001"+
		"\u0000\u0000\u0000lf\u0001\u0000\u0000\u0000lm\u0001\u0000\u0000\u0000"+
		"m \u0001\u0000\u0000\u0000nr\u0005\"\u0000\u0000oq\b\u0003\u0000\u0000"+
		"po\u0001\u0000\u0000\u0000qt\u0001\u0000\u0000\u0000rp\u0001\u0000\u0000"+
		"\u0000rs\u0001\u0000\u0000\u0000su\u0001\u0000\u0000\u0000tr\u0001\u0000"+
		"\u0000\u0000u\u007f\u0005\"\u0000\u0000vz\u0005\'\u0000\u0000wy\b\u0004"+
		"\u0000\u0000xw\u0001\u0000\u0000\u0000y|\u0001\u0000\u0000\u0000zx\u0001"+
		"\u0000\u0000\u0000z{\u0001\u0000\u0000\u0000{}\u0001\u0000\u0000\u0000"+
		"|z\u0001\u0000\u0000\u0000}\u007f\u0005\'\u0000\u0000~n\u0001\u0000\u0000"+
		"\u0000~v\u0001\u0000\u0000\u0000\u007f\"\u0001\u0000\u0000\u0000\u0080"+
		"\u0084\u0005#\u0000\u0000\u0081\u0083\b\u0005\u0000\u0000\u0082\u0081"+
		"\u0001\u0000\u0000\u0000\u0083\u0086\u0001\u0000\u0000\u0000\u0084\u0082"+
		"\u0001\u0000\u0000\u0000\u0084\u0085\u0001\u0000\u0000\u0000\u0085$\u0001"+
		"\u0000\u0000\u0000\u0086\u0084\u0001\u0000\u0000\u0000\u0087\u0089\u0005"+
		"\r\u0000\u0000\u0088\u0087\u0001\u0000\u0000\u0000\u0088\u0089\u0001\u0000"+
		"\u0000\u0000\u0089\u008a\u0001\u0000\u0000\u0000\u008a\u008b\u0005\n\u0000"+
		"\u0000\u008b&\u0001\u0000\u0000\u0000\u008c\u008e\u0007\u0006\u0000\u0000"+
		"\u008d\u008c\u0001\u0000\u0000\u0000\u008e\u008f\u0001\u0000\u0000\u0000"+
		"\u008f\u008d\u0001\u0000\u0000\u0000\u008f\u0090\u0001\u0000\u0000\u0000"+
		"\u0090\u0091\u0001\u0000\u0000\u0000\u0091\u0092\u0006\u0013\u0000\u0000"+
		"\u0092(\u0001\u0000\u0000\u0000\u000b\u0000^djlrz~\u0084\u0088\u008f\u0001"+
		"\u0006\u0000\u0000";
	public static final ATN _ATN =
		new ATNDeserializer().deserialize(_serializedATN.toCharArray());
	static {
		_decisionToDFA = new DFA[_ATN.getNumberOfDecisions()];
		for (int i = 0; i < _ATN.getNumberOfDecisions(); i++) {
			_decisionToDFA[i] = new DFA(_ATN.getDecisionState(i), i);
		}
	}
}