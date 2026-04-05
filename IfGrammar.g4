grammar IfGrammar;

// ─── Parser Rules ────────────────────────────────────────────────────────────

program
    : statement+ EOF
    ;

statement
    : ifStmt
    | COMMENT NEWLINE?
    ;

ifStmt
    : IF condition COLON NEWLINE block
      (ELIF condition COLON NEWLINE block)*
      (ELSE COLON NEWLINE block)?
    ;

// Bloque: una o más sentencias entre marcadores INDENT / DEDENT
block
    : INDENT NEWLINE? statement+ DEDENT NEWLINE?
    ;

condition
    : expr (relOp expr)?
    ;

expr
    : ID
    | NUMBER
    | STRING
    | expr PLUS  expr
    | expr MINUS expr
    ;

relOp
    : EQ | NEQ | LT | GT | LE | GE
    ;

// ─── Lexer Rules ─────────────────────────────────────────────────────────────

IF      : 'if'    ;
ELIF    : 'elif'  ;
ELSE    : 'else'  ;
INDENT  : 'INDENT';
DEDENT  : 'DEDENT';

EQ      : '==' ;
NEQ     : '!=' ;
LE      : '<=' ;
GE      : '>=' ;
LT      : '<'  ;
GT      : '>'  ;
PLUS    : '+'  ;
MINUS   : '-'  ;
COLON   : ':'  ;

// ID: letra o '_' al inicio, luego letras/dígitos/'_'
ID      : [a-zA-Z_][a-zA-Z_0-9]* ;

// NUMBER: entero o decimal
NUMBER  : [0-9]+ ('.' [0-9]+)? ;

// STRING: comillas dobles o simples
STRING  : '"'  (~["\r\n])* '"'
        | '\'' (~['\r\n])* '\''
        ;

// COMMENT: desde '#' hasta fin de línea
COMMENT : '#' ~[\r\n]* ;

NEWLINE : '\r'? '\n' ;

// Espacios y tabs se ignoran
WS      : [ \t]+ -> skip ;
