-- English rendering. GLUE marks a place where the display has no space (as in o(t),
-- L_z, "number,"), PARA a paragraph break, and INMARK/NEXTMARK/OUTMARK a bullet list.
-- The Markdown tokenizer in reader.py restores all of them from the visible text, so
-- spacing, paragraphs and lists are parsed.
concrete IREng of IR = {
  param
    SKind = KLet | KSup | KThere | KThen | KList ;
    -- Denied: a claim that ends in "does not hold", a negated label ("x is not *finite*", "M does not *halt*") or a negated frame ("X is not *label* for Y"); it joins "and"/"or" like an atom but takes
    -- no trailing quantifier, since "P does not hold for every x" could deny the quantifier.
    -- Exist: "there is … such that P" with no comma of its own; Listed: "A, B and C" or "…, and R" (commas).
    PKind = Atom | Denied | Conj | Disj | Cond | Quant | Post | Exist | Listed ;
    Count = One | Many ;
    -- Simple: names, numerals, {…}; Applied: applications f(x), *label*(x); Named: a label alone, *label*;
    -- Infix: a ∖ b, a mod b; Sum, Prod, Power: arithmetic a + b, a · b, a ^ b, with the usual precedence;
    -- Phrase: “the *label* of x”, a noun phrase that ends in a simple term; Described: other noun phrases.
    -- BOr, BAnd, BNot: Boolean a ∨ b, a ∧ b, ¬a.
    -- Negated: a negation −a; NegProd, NegQuot: a product or quotient whose first factor is a negation, −2 · x, −b / c.
    -- Valued: “the value of P at x”, a Phrase that is bracketed beside a relation as well (relSide).
    TPrec = Simple | Applied | Named | Infix | Sum | Prod | Quot | Power | BOr | BAnd | BNot | Phrase | Described
          | Negated | NegProd | NegQuot | Valued ;
    -- A type with a symbol (ℕ, α) is bound as "x ∈ ℕ" or "S ⊆ α"; other types in words.
    Sym = HasSym | NoSym ;
    -- A label that begins with a verb (has, is, can, …) takes no copula: "H has …", not "H is has …".
    Verbal = Copular | Verb ;
    -- A verb label's negation: "X does not *have* …" (DoesNot); a label that begins with "is" or "are" keeps "it is
    -- false that X *is P*" (ItIsFalse), since "X is not *P*" is the negation of a label *P*.
    NegForm = DoesNot | ItIsFalse ;
    -- Where a predicate ends: at its label ("*log space*") or after an argument ("*disjoint* from B").
    Ends = AtLabel | AtArgument ;
    -- What a type constructor needs to know about its argument to choose its wording (KProd: a product, A × B).
    TyKind = KNat | KVar | KFun | KProd | KOther ;
  lincat
    Doc, Var, Ref, Concl, Numeral, Args, Items, ClassAdj, Val = Str ;
    -- A pattern (s) and, for the second part of a pair, its parts without brackets (tail): (a, b, c) is (a, (b, c)).
    Pat = {s, tail : Str} ;
    -- A structure's element by its fields: s “*T* whose *f* is X and whose *g* is Y” (a term: “the …”), w the fields
    -- alone “whose *f* is X and whose *g* is Y” (a structure's entry, after its type).
    Made = {s, w : Str} ;
    Doms = {s, sym : Str} ;
    Lbl = {s, pl, art, neg : Str ; v : Verbal ; nk : NegForm} ;   -- neg: “does not *have* …” (IsNotLbl)
    Binds = {s : Str ; n : Count} ;
    -- a: the conditions joined by "and" alone (ForallWith), where a comma ends them.
    Conds = {s, a : Str ; n : Count} ;
    Cmp, Each = {s : Str} ;
    Term = {s : Str ; p : TPrec} ;
    -- inl: the same sentences on one line (inside a bullet); afterSup: the form right after
    -- an assumption ("Then there is …"); items: the bullets alone, for a list that follows a choice
    -- ("… with the following properties:").
    Outline = {s, inl, afterSup, afterSupInl, items : Str ; k : SKind} ;
    -- c: the form that starts a sentence.
    Prop = {s, c : Str ; k : PKind} ;
    -- ref: the type as the domain or codomain of a function ("lists of natural numbers", "ℕ"). inner: the symbol
    -- without its outer brackets where they only group an arrow, so a curried type reads (A → B → C).
    Ty = {sg, pl, compl, sym, bind, art, ref, inner : Str ; has : Sym ; kind : TyKind} ;
    TyArgs = {s, c : Str ; n : Count} ;
    Names = {s, c : Str ; n : Count} ;   -- s: "x, y and z"; c: "x, y, z"
    Pred = {s : Str ; v : Verbal ; e : Ends} ;
    TyUs = {names, univs : Str ; n : Count} ;   -- "F, Input and Register", "u_1, u_2 and u_3"   -- without the copula: "*log space*" (Copular), "*decides* A" (Verb)
    -- A case of a match: its pattern and its value.
    Case = {p, v : Str} ;
  oper
    glue : Str -> Str -> Str = \a,b -> a ++ "GLUE" ++ b ;
    stop : Str = "GLUE" ++ "." ;
    comma : Str = "GLUE" ++ "," ;
    colon : Str = "GLUE" ++ ":" ;
    sub : Str -> Str -> Str = \l,i -> l ++ "GLUE" ++ "_" ++ "GLUE" ++ i ;
    paren : Str -> Str = \s -> "(" ++ "GLUE" ++ s ++ "GLUE" ++ ")" ;
    braces : Str -> Str = \s -> "{" ++ "GLUE" ++ s ++ "GLUE" ++ "}" ;
    bullets : Str -> Str = \s -> colon ++ "INMARK" ++ s ++ "OUTMARK" ;
    -- Introductions share a paragraph, and so do the sentences of a conclusion.
    -- Each assumption and each choice is a paragraph of its own.
    continue : SKind -> {s, inl, afterSup, afterSupInl, items : Str ; k : SKind} -> Str = \cur,d ->
      case <cur, d.k> of { <KLet, KLet> => d.s ; <KThen, KThen> => d.s ; <KThere, KThen> => d.s ;
                           <KThen, KList> => d.s ; <KThere, KList> => d.s ;
                           _ => "PARA" ++ d.s } ;
    sentence : SKind -> Str -> {s, inl, afterSup, afterSupInl, items : Str ; k : SKind} ->
               {s, inl, afterSup, afterSupInl, items : Str ; k : SKind} = \k,s,d ->
      let t : Str = s ++ stop in
      {s = t ++ continue k d ; inl = t ++ d.inl ; afterSup = t ++ continue k d ; afterSupInl = t ++ d.inl ;
       items = [] ; k = k} ;
    final : Str -> {s, inl, afterSup, afterSupInl, items : Str ; k : SKind} = \s ->
      {s = s ; inl = s ; afterSup = s ; afterSupInl = s ; items = [] ; k = KThen} ;
    -- A choice: "There is x ∈ T with the following property." and the rest of the text; when the
    -- rest is a list, "There is x ∈ T with the following properties:" and the bullets.
    choice : Str -> Str -> Str -> {s, inl, afterSup, afterSupInl, items : Str ; k : SKind} ->
             {s, inl, afterSup, afterSupInl, items : Str ; k : SKind} = \there,thenThere,head,d ->
      case d.k of {
        KList => let c : Str = head ++ "with the following properties" ++ d.items in
          {s = there ++ c ; inl = there ++ c ; afterSup = thenThere ++ c ; afterSupInl = thenThere ++ c ;
           items = [] ; k = KThere} ;
        _ => let c : Str = head ++ "with the following property" ++ stop in
          {s = there ++ c ++ continue KThere d ; inl = there ++ c ++ d.inl ;
           afterSup = thenThere ++ c ++ continue KThere d ; afterSupInl = thenThere ++ c ++ d.inl ;
           items = [] ; k = KThere} } ;
    atom : Str -> {s, c : Str ; k : PKind} = \s -> {s = s ; c = s ; k = Atom} ;
    -- The condition of "(a if P, and b otherwise)": bracketed when it is an implication, an equivalence, a
    -- quantified statement (existential ones too: a reader may take ", and b otherwise" into "such that") or a list.
    condition : {s, c : Str ; k : PKind} -> Str = \p -> case p.k of {
        Cond | Quant | Exist | Listed | Post => paren p.s ; _ => p.s } ;
    -- An existential statement keeps the kind Quant when its body would bring commas or an "if" into the sentence.
    existsKind : PKind -> PKind = \k -> case k of { Cond | Quant | Listed => Quant ; _ => Exist } ;
    -- Predicates of one subject are a conjunction: bracketed as a left operand of "and", like P and Q.
    preds : Str -> {s, c : Str ; k : PKind} = \s -> {s = s ; c = s ; k = Conj} ;
    listedPreds : Str -> {s, c : Str ; k : PKind} = \s -> {s = s ; c = s ; k = Listed} ;
    -- "is" before a predicate with a copula, except right after a label with one ("is *A*, *B* and *decides* X"):
    -- after an argument it is said again, or "*disjoint* from B and *finite*" reads "disjoint from (B and finite)".
    copula : Verbal -> Str = \v -> case v of { Copular => "is" ; Verb => [] } ;
    following : {v : Verbal ; e : Ends} -> {s : Str ; v : Verbal} -> Str = \prev,q -> case <prev.v, prev.e, q.v> of {
        <Copular, AtLabel, Copular> => q.s ; <_, _, Copular> => "is" ++ q.s ; _ => q.s } ;
    fails : Str -> {s, c : Str ; k : PKind} = \s -> {s = s ++ "does not hold" ; c = s ++ "does not hold" ; k = Denied} ;
    -- A negated sentence frame ("X is not *label* for Y"), made in the lexicon: also no quantifier after it.
    denied : Str -> {s, c : Str ; k : PKind} = \s -> {s = s ; c = s ; k = Denied} ;
    -- A claim that begins with an English word has a capitalized form.
    worded : Str -> Str -> Str -> PKind -> {s, c : Str ; k : PKind} = \lower,upper,rest,k ->
      {s = lower ++ rest ; c = upper ++ rest ; k = k} ;
    -- A compound left operand is bracketed; a right operand is bracketed when it is a
    -- different connective, so "and" and "or" never hide a scope.
    left : {s, c : Str ; k : PKind} -> Str = \p -> case p.k of { Atom | Denied => p.s ; _ => paren p.s } ;
    leftC : {s, c : Str ; k : PKind} -> Str = \p -> case p.k of { Atom | Denied => p.c ; _ => paren p.s } ;
    -- A later operand of a list: a denied claim too is bracketed, or "A and B does not hold" would read as denying both.
    later : {s, c : Str ; k : PKind} -> Str = \p -> case p.k of { Atom => p.s ; _ => paren p.s } ;
    -- What "it is not the case that" denies: bracketed when it is a list or a connective, so its scope is seen.
    denial : {s, c : Str ; k : PKind} -> Str = \p -> case p.k of { Conj | Disj | Listed | Cond => paren p.s ; _ => p.s } ;
    -- A right operand with a quantifier after it is bracketed too: "A and (B for every i ∈ I)", since "A and B for
    -- every i ∈ I" could put A under the quantifier.
    rightOf : PKind -> {s, c : Str ; k : PKind} -> Str = \op,q -> case <op, q.k> of {
        <Conj, Disj> => paren q.s ; <Conj, Cond> => paren q.s ; <Conj, Denied> => paren q.s ; <Disj, Denied> => paren q.s ;
        <Conj, Post> => paren q.s ; <Disj, Post> => paren q.s ;
        <Disj, Conj> => paren q.s ; <Disj, Cond> => paren q.s ; <Disj, Listed> => paren q.s ;
        <Cond, Atom> => q.s ; <Cond, _> => paren q.s ;
        _ => q.s } ;
    simple : Str -> {s : Str ; p : TPrec} = \s -> {s = s ; p = Simple} ;
    described : Str -> {s : Str ; p : TPrec} = \s -> {s = s ; p = Described} ;
    infix : Str -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} = \op,a,b ->
      {s = tight a ++ op ++ tight b ; p = Infix} ;
    -- Arithmetic with the usual precedence, as Lean parses it: + and − bind loosest and group to the left, then · and /
    -- (also to the left), then ^, whose base and exponent are bracketed unless simple. So 2 · M ^ 2 + 1 is
    -- (2 · (M ^ 2)) + 1, and a − (b + c), a / (b · c) and (a + b) ^ d keep their brackets.
    -- A negation is bracketed after an operator and as the base of a power, a − (−b), a − (−2 · x), y · (−2), (−1)ⁿ, but
    -- not at the start of a sum or a product, −2 · x − 3 · y, −b / (2 · a); −(x²) is the negation of a power.
    sumOp : Str -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} = \op,a,b ->
      {s = sumSide a ++ op ++ prodSide b ; p = Sum} ;
    -- A quotient is bracketed as an operand of · or /: (a / b) · c and (a / b) / c, never a / b · c.
    prodOp : Str -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} = \op,a,b ->
      {s = prodLeft a ++ op ++ powSide b ; p = case a.p of { Negated | NegProd => NegProd ; _ => Prod }} ;
    quotOp : Str -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} = \op,a,b ->
      {s = prodLeft a ++ op ++ powSide b ; p = case a.p of { Negated | NegProd => NegQuot ; _ => Quot }} ;
    -- A power is written with its exponent raised, a<sup>b</sup>: the raised text is the whole exponent, so it needs
    -- no brackets; the base keeps them unless simple, (a + b)<sup>2</sup>.
    powOp : {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} = \a,b ->
      {s = raised (tight a) b.s ; p = Power} ;
    -- Boolean ∨ and ∧ group to the left, like + and ·: a ∨ b ∨ c is (a ∨ b) ∨ c; a ∨ (b ∨ c), (a ∧ b) ∨ c and any
    -- other compound operand keep their brackets. ¬a binds tightest but is not an application: applied to
    -- arguments it is bracketed, (¬f)(x), so that ¬f(x) is only ¬(f(x)).
    boolOp : Str -> TPrec -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} = \o,k,a,b ->
      {s = boolSide k a ++ o ++ notSide b ; p = k} ;
    boolSide : TPrec -> {s : Str ; p : TPrec} -> Str = \k,t -> case <k, t.p> of {
      <BOr, BOr> | <BAnd, BAnd> => t.s ; _ => notSide t } ;
    notSide : {s : Str ; p : TPrec} -> Str = \t -> case t.p of { Simple | Applied | Named | BNot => t.s ; _ => paren t.s } ;
    raised : Str -> Str -> Str = \a,b -> glue (glue (glue a "<sup>") b) "</sup>" ;
    sumSide : {s : Str ; p : TPrec} -> Str = \t -> case t.p of {
      Simple | Applied | Named | Sum | Prod | Quot | Power | Negated | NegProd | NegQuot => t.s ; _ => paren t.s } ;
    -- The right operand of + and −: a product or a quotient as it is, a + b · c, a − b / c (v0.2: a quotient was
    -- bracketed, a / b + (b / a)).
    prodSide : {s : Str ; p : TPrec} -> Str = \t -> case t.p of {
      Simple | Applied | Named | Prod | Quot | Power => t.s ; _ => paren t.s } ;
    -- The left operand of · and /.
    prodLeft : {s : Str ; p : TPrec} -> Str = \t -> case t.p of {
      Simple | Applied | Named | Prod | Power | Negated | NegProd => t.s ; _ => paren t.s } ;
    powSide : {s : Str ; p : TPrec} -> Str = \t -> case t.p of {
      Simple | Applied | Named | Power => t.s ; _ => paren t.s } ;
    -- Operands of a relation bracket a noun phrase that may run on (Described); operands of an operator
    -- bracket anything compound.
    operand : {s : Str ; p : TPrec} -> Str = \t -> case t.p of { Described => paren t.s ; _ => t.s } ;
    tight : {s : Str ; p : TPrec} -> Str = \t -> case t.p of { Simple | Applied | Named => t.s ; _ => paren t.s } ;
    -- The object of a noun phrase ("the constant function −N", "the sum of −a over all x"): as tight, but a negation
    -- stays unbracketed there, as in v0.1; only an operator or a symbol before it brackets it.
    npObj : {s : Str ; p : TPrec} -> Str = \t -> case t.p of { Simple | Applied | Named | Negated => t.s ; _ => paren t.s } ;
    applied : Str -> {s : Str ; p : TPrec} = \s -> {s = s ; p = Applied} ;
    -- An argument of a sentence frame next to the frame's own label: a label alone is bracketed too,
    -- so that two frames cannot both read “*A* *B* for X”.
    beside : {s : Str ; p : TPrec} -> Str = \t -> case t.p of { Described | Named => paren t.s ; _ => t.s } ;
    -- The two sides of a relation (=, <, ∣, …, and → or = o( ) in a limit): as operand, and “the value of P at x” is
    -- bracketed too, "(the value of P at x) = 0", so that "at x = 0" is not read together. Elsewhere it stays
    -- unbracketed, |the value of P at x|, ⌊the value of P at x⌋.
    relSide : {s : Str ; p : TPrec} -> Str = \t -> case t.p of { Described | Valued => paren t.s ; _ => t.s } ;
    relation : Str -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} -> {s, c : Str ; k : PKind} = \op,a,b ->
      atom (relSide a ++ op ++ relSide b) ;
    inRel : Str -> {sym : Str} -> {s : Str ; p : TPrec} -> {s : Str ; p : TPrec} -> {s, c : Str ; k : PKind} = \op,t,a,b ->
      worded "in" "In" (t.sym ++ comma ++ relSide a ++ op ++ relSide b) Quant ;
    -- "Let x be <noun phrase>" but "Let x = <formula>".
    be : {s : Str ; p : TPrec} -> Str = \t -> case t.p of { Phrase | Described | Valued => "be" ++ t.s ; _ => "=" ++ t.s } ;
    -- "Let z ∈ ℕ" or "Let x be a sequence of natural numbers".
    being : Str -> {sg, pl, compl, sym, bind, art : Str ; has : Sym ; kind : TyKind} -> Str = \x,t ->
      case t.has of { HasSym => x ++ t.bind ; NoSym => x ++ "be" ++ t.art ++ t.sg ++ t.compl } ;
    -- "T ∈ ℕ" or "a word c over A".
    some : Str -> {sg, pl, compl, sym, bind, art : Str ; has : Sym ; kind : TyKind} -> Str = \x,t ->
      case t.has of { HasSym => x ++ t.bind ; NoSym => t.art ++ t.sg ++ x ++ t.compl } ;
    -- "x ∈ ℕ" or "word x over A" after "every" or "no".
    bare : Str -> {sg, pl, compl, sym, bind, art : Str ; has : Sym ; kind : TyKind} -> Str = \x,t ->
      case t.has of { HasSym => x ++ t.bind ; NoSym => t.sg ++ x ++ t.compl } ;
    plural : {sg, pl, compl, sym, bind, art : Str ; has : Sym ; kind : TyKind} -> Str = \t ->
      case t.has of { HasSym => t.sym ; NoSym => t.pl ++ t.compl } ;
    -- A parameter after "over" (TLblOver): a type variable or a type with a symbol as it is (α, ℕ), a type in words
    -- bracketed.
    over_param : {sg, pl, compl, sym, bind, art, ref, inner : Str ; has : Sym ; kind : TyKind} -> Str = \t ->
      case t.kind of { KVar => t.sym ; _ => case t.has of { HasSym => t.sym ; NoSym => paren (t.pl ++ t.compl) } } ;
    over_sym : {sg, pl, compl, sym, bind, art, ref, inner : Str ; has : Sym ; kind : TyKind} -> Str = \t ->
      case t.kind of { KVar => t.sym ; _ => case t.has of { HasSym => t.sym ; NoSym => paren t.sym } } ;
    worded_ty : Str -> Str -> Str -> Str -> Str -> {sg, pl, compl, sym, bind, art, ref, inner : Str ; has : Sym ; kind : TyKind} =
      \sg,pl,compl,sym,art -> {sg = sg ; pl = pl ; compl = compl ; sym = sym ; bind = [] ; art = art ; ref = sym ;
                              inner = sym ; has = NoSym ; kind = KOther} ;
    symbol_ty : Str -> Str -> Str -> Str -> {sg, pl, compl, sym, bind, art, ref, inner : Str ; has : Sym ; kind : TyKind} =
      \sg,pl,sym,art -> {sg = sg ; pl = pl ; compl = [] ; sym = sym ; bind = "∈" ++ sym ; art = art ; ref = sym ;
                          inner = sym ; has = HasSym ; kind = KOther} ;
    -- A collection type as a domain or codomain is named in words, unless its elements are
    -- functions: "a function from lists of natural numbers to ℕ", never two "from … to" in a row.
    collection : Str -> Str -> {sym, pl, compl : Str ; kind : TyKind} -> Str = \words,sym,t ->
      case t.kind of { KFun => sym ; _ => words } ;
    -- "x ∈ ℕ", or "elements x of A" for a type without a symbol, after "over all".
    every : Str -> {pl, compl, sym, bind : Str ; has : Sym} -> Str = \x,t ->
      case t.has of { HasSym => x ++ t.bind ; NoSym => t.pl ++ x ++ t.compl } ;
    -- A function type's codomain in symbols: bracketed when it is a function too, "(A → (B → C))", since only
    -- "a function from A and B to C" (TFunMany) writes "(A → B → C)".
    codomain : {sym, inner : Str ; kind : TyKind} -> Str = \b -> case b.kind of { KFun => b.sym ; _ => b.inner } ;
    tyArg : {sym : Str ; has : Sym} -> Str = \t -> case t.has of { HasSym => t.sym ; NoSym => "the type" ++ t.sym } ;
    -- Two or more objects of one type: "q, w, h ∈ ℕ" or "words x and y over A".
    group : Str -> {s, c : Str ; n : Count} -> {pl, compl, bind : Str ; has : Sym} -> Str = \x,ns,t ->
      case t.has of { HasSym => x ++ comma ++ ns.c ++ t.bind ; NoSym => t.pl ++ listed x ns ++ t.compl } ;
    listed : Str -> {s : Str ; n : Count} -> Str = \x,xs ->
      case xs.n of { One => x ++ "and" ++ xs.s ; Many => x ++ comma ++ xs.s } ;
  lin
    Reading d = d.s ;

    LetTy x t d = sentence KLet ("Let" ++ being x t) d ;
    LetMany ns t d = sentence KLet ("Let" ++ ns.s ++ "be" ++ t.pl ++ t.compl) d ;
    LetTypesIn ts d = sentence KLet ("Let" ++ ts.names ++ "be types in universes" ++ ts.univs ++ comma ++ "respectively") d ;
    TwoTyU x u y v = {names = x ++ "and" ++ y ; univs = u ++ "and" ++ v ; n = Many} ;
    MoreTyU x u r = {names = listed x {s = r.names ; n = r.n} ; univs = listed u {s = r.univs ; n = r.n} ; n = Many} ;
    -- The condition after "with" is bracketed when it is compound ("with (for every y, P)"), like a case's.
    LetTyWith x t p d = sentence KLet ("Let" ++ being x t ++ "with" ++ condition p) d ;
    -- "Let f be the function from ℝ to ℝ defined by f(x) = 2 / (x + 1)."; "… defined by S(x, y) = …" for two arguments.
    LetFunDef f t xs b d = sentence KLet ("Let" ++ f ++ "be" ++ "the" ++ t.sg ++ t.compl ++ "defined" ++ "by"
                                          ++ glue f (paren xs.c) ++ "=" ++ operand b) d ;
    -- "Call a set S of integers good if (for every a ∈ S, a > 0)."; a compound Q is bracketed, as after "with".
    CallIf g x t q d = sentence KLet ("Call" ++ some x t ++ g ++ "if" ++ condition q) d ;
    LetIn x a d = sentence KLet ("Let" ++ x ++ "∈" ++ operand a) d ;
    LetInWith x a p d = sentence KLet ("Let" ++ x ++ "∈" ++ operand a ++ "with" ++ condition p) d ;
    LetGe x lo d = sentence KLet ("Let" ++ x ++ "≥" ++ operand lo) d ;
    LetGeWith x lo p d = sentence KLet ("Let" ++ x ++ "≥" ++ operand lo ++ "with" ++ condition p) d ;
    AssumeDecEq a d = sentence KLet ("Assume that equality on" ++ operand a ++ "is decidable") d ;
    AssumeInfinite a d = sentence KLet ("Assume that" ++ a ++ "is infinite") d ;
    AssumeClass a l d = case l.v of {
      Copular => sentence KLet ("Assume that" ++ operand a ++ "is" ++ l.s) d ;
      Verb => sentence KLet ("Assume that" ++ operand a ++ l.s) d } ;
    -- Adjacent instance arguments of one class with one argument each: [c a] [c b] in this order.
    AssumeClassTwo a b l d = sentence KLet ("Assume that" ++ a ++ "and" ++ b ++ "are" ++ l.s) d ;
    AssumeClassThree a b c l d = sentence KLet ("Assume that" ++ a ++ comma ++ b ++ "and" ++ c ++ "are" ++ l.s) d ;
    -- A class named by a noun takes its plural after "are both" / "are all": "Assume that G and H are both *groups*."
    -- "both" and "all" keep the text apart from AssumeClassTwo's where a label's plural is its singular.
    AssumeClassTwoNoun a b l d = sentence KLet ("Assume that" ++ a ++ "and" ++ b ++ "are" ++ "both" ++ l.pl) d ;
    AssumeClassThreeNoun a b c l d = sentence KLet ("Assume that" ++ a ++ comma ++ b ++ "and" ++ c ++ "are" ++ "all" ++ l.pl) d ;
    -- Adjacent instance arguments of different classes on the same argument: [x a] [y a] in this order.
    AssumeIsTwo a x y d = sentence KLet ("Assume that" ++ a ++ "is" ++ x ++ "and" ++ y) d ;
    AssumeIsThree a x y z d = sentence KLet ("Assume that" ++ a ++ "is" ++ x ++ comma ++ y ++ "and" ++ z) d ;
    ClassLbl l = l.s ;
    ClassNoun l = l.art ++ l.s ;
    AssumeClassNoun a l d = sentence KLet ("Assume that" ++ operand a ++ "is" ++ l.art ++ l.s) d ;
    ClassInfinite = "infinite" ;
    Define x v d = sentence KLet ("Let" ++ x ++ be v) d ;
    -- The value is bracketed when it is a noun phrase that may run on, so that the type after it is not read into it.
    DefineTy x t v d = sentence KLet ("Let" ++ x ++ be {s = operand v ; p = v.p} ++ comma ++ t.art ++ t.sg ++ t.compl) d ;
    AssumeClassOver l ts d = sentence KLet ("Assume that" ++ glue l.s (paren ts.c)) d ;
    -- Consecutive assumptions share a paragraph.
    Suppose p d = let s : Str = "Suppose that" ++ p.s ++ stop ;
                      next : Str = case d.k of { KSup => d.afterSup ; _ => "PARA" ++ d.afterSup } in
        {s = s ++ next ; inl = s ++ d.afterSupInl ; afterSup = s ++ next ; afterSupInl = s ++ d.afterSupInl ;
         items = [] ; k = KSup} ;
    SupposeNamed h p d = let s : Str = "Suppose that" ++ p.s ++ comma ++ "and call this assumption" ++ h ++ stop ;
                             next : Str = case d.k of { KSup => d.afterSup ; _ => "PARA" ++ d.afterSup } in
        {s = s ++ next ; inl = s ++ d.afterSupInl ; afterSup = s ++ next ; afterSupInl = s ++ d.afterSupInl ;
         items = [] ; k = KSup} ;
    ThereIs x t ns d = choice "There is" "Then there is" (some x t ++ comma ++ "depending only on" ++ ns.s ++ comma) d ;
    ThereIsFree x t d = choice "There is" "Then there is" (some x t) d ;
    ThereAre bs ns d = choice "There are" "Then there are" (bs.s ++ comma ++ "depending only on" ++ ns.s ++ comma) d ;
    ThereAreFree bs d = choice "There are" "Then there are" bs.s d ;
    OneBind x t = {s = some x t ; n = One} ;
    MoreBinds x t bs = {s = listed (some x t) bs ; n = Many} ;
    ManyBind x ns t = {s = group x ns t ; n = One} ;
    ManyBinds x ns t bs = {s = listed (group x ns t) bs ; n = Many} ;

    FactNamed h p d = sentence KThen (p.c ++ "GLUE" ++ ";" ++ "call this fact" ++ h) d ;
    Then c = final ("Then" ++ c) ;
    Claim p = final (p.c ++ stop) ;
    Obtain t = final ("Together" ++ comma ++ "these make" ++ t.art ++ t.sg ++ t.compl ++ stop) ;
    Make x t = final ("Together" ++ comma ++ "these make the" ++ t.sg ++ t.compl ++ x.w ++ stop) ;
    MadeTerm x = described ("the" ++ x.s) ;
    Finally p = p.s ++ stop ;
    Also p c = p.s ++ stop ++ "Also" ++ comma ++ c ;
    AllHold xs = let s : Str = "All of the following hold" ++ bullets xs in
      {s = s ; inl = s ; afterSup = s ; afterSupInl = s ; items = bullets xs ; k = KList} ;
    Equivalent a b = final ("The following are equivalent" ++ bullets (a.inl ++ "NEXTMARK" ++ b.inl)) ;
    EitherOr a b = final ("At least one of the following holds" ++ bullets (a.inl ++ "NEXTMARK" ++ b.inl)) ;
    ExactlyOne p q = final ("Exactly one of the following holds" ++ bullets (p.c ++ stop ++ "NEXTMARK" ++ q.c ++ stop)) ;
    -- A definition whose right side is a text: "P if and only if the following holds." and the text. (A definition
    -- P ↔ Q or X = Y with a short right side reads like any statement.)
    ByDefinitionThen p d = let s : Str = "By" ++ "definition" ++ comma ++ left p ++ "if and only if the following holds" ++ stop in
      {s = s ++ "PARA" ++ d.s ; inl = s ++ d.inl ; afterSup = s ++ "PARA" ++ d.s ; afterSupInl = s ++ d.inl ;
       items = [] ; k = KThen} ;
    -- A definition's own claim (the glossary): "By definition, *f*(x) = …", "By definition, H is *X* if and only if …".
    ByDefinitionConcl c = final ("By" ++ "definition" ++ comma ++ c) ;
    -- "By definition, X is the maximum of v over all x with the following properties, or 0 if they hold for no x:"
    -- and the bullets (the conditions of FinSupAllWhere…, one per bullet). Not "or 0 if there are none", which may be
    -- read as "if no property is listed"; nor "if no x satisfies all of them", which
    -- reads as broken English when the variable's name is a plural word ("no blocks satisfies").
    ByDefinitionMax t x xs v = final ("By" ++ "definition" ++ comma ++ operand t ++ "is the maximum of" ++ npObj v
                                      ++ "over all" ++ x ++ "with the following properties" ++ comma
                                      ++ "or 0 if they hold for no" ++ x ++ bullets xs) ;
    ByDefinitionMax2 t x y xs v = final ("By" ++ "definition" ++ comma ++ operand t ++ "is the maximum of" ++ npObj v
                                         ++ "over all" ++ x ++ "and" ++ y ++ "with the following properties" ++ comma
                                         ++ "or 0 if they hold for no pair" ++ paren (x ++ comma ++ y)
                                         ++ bullets xs) ;
    ByDefinitionMax3 t x y z xs v = final ("By" ++ "definition" ++ comma ++ operand t ++ "is the maximum of" ++ npObj v
                                           ++ "over all" ++ x ++ comma ++ y ++ "and" ++ z
                                           ++ "with the following properties" ++ comma ++ "or 0 if they hold for no triple"
                                           ++ paren (x ++ comma ++ y ++ comma ++ z)
                                           ++ bullets xs) ;
    -- A type defined as another, in the plural: "By definition, *words* are lists of Booleans."
    DefinedType a b = final ("By" ++ "definition" ++ comma ++ a.pl ++ a.compl ++ "are" ++ b.pl ++ b.compl ++ stop) ;
    DefinedTypeArgs l xs b = final ("Elements of" ++ glue l.s (paren xs) ++ "are" ++ b.pl ++ b.compl ++ stop) ;
    OneItem o = o.inl ;
    MoreItems o xs = o.inl ++ "NEXTMARK" ++ xs ;

    TNat = {sg = "natural number" ; pl = "natural numbers" ; compl = [] ; sym = "ℕ" ; bind = "∈" ++ "ℕ" ;
            art = "a" ; ref = "ℕ" ; inner = "ℕ" ; has = HasSym ; kind = KNat} ;
    TReal = symbol_ty "real number" "real numbers" "ℝ" "a" ;
    TInt = symbol_ty "integer" "integers" "ℤ" "an" ;
    TComplex = symbol_ty "complex number" "complex numbers" "ℂ" "a" ;
    TBool = worded_ty "Boolean" "Booleans" [] "Bool" "a" ;
    TProp = worded_ty "proposition" "propositions" [] "Prop" "a" ;
    TType = worded_ty "type" "types" [] "Type" "a" ;
    TType0 = worded_ty "type" "types" ("in" ++ "universe" ++ "0") "Type₀" "a" ;
    TTypeU u = worded_ty "type" "types" ("in universe" ++ u) ("Type" ++ u) "a" ;
    -- A compound claim is bracketed, so that "X is a proof that P and Q" does not also read as a proof of both.
    TProof p = worded_ty "proof" "proofs" ("that" ++ left p) (paren ("a proof that" ++ p.s)) "a" ;
    TSort = worded_ty "sort" "sorts" [] "Sort" "a" ;
    -- An element of a type variable is described in words, so "x ∈ X" always means a set.
    TVar a = {sg = "element" ; pl = "elements" ; compl = "of" ++ a ; sym = a ; bind = [] ; art = "an" ; ref = a ;
              inner = a ; has = NoSym ; kind = KVar} ;
    -- The values of a function variable, such as L(i), as a type.
    TVarApp x xs = worded_ty "element" "elements" ("of" ++ glue x (paren xs)) (glue x (paren xs)) "an" ;
    -- The elements of a set S as a type (↥S). “member”, not “element”, so it never reads as TVar.
    TMember a = worded_ty "member" "members" ("of" ++ operand a) (glue "↥" (tight a)) "a" ;
    -- Fin k, the natural numbers below k. For Fin (m + 1), and for Fin with a numeral, the largest
    -- one is shown: {0, …, m}. A compound m is bracketed, so {0, …, (k − 1)} is not {0, …, k − 1}.
    TFin k = let sym : Str = braces ("0" ++ comma ++ "…" ++ comma ++ tight k ++ "−" ++ "1") in
      symbol_ty ("element" ++ "of" ++ sym) ("elements" ++ "of" ++ sym) sym "an" ;
    TFinUpTo m = let sym : Str = braces ("0" ++ comma ++ "…" ++ comma ++ tight m) in
      symbol_ty ("element" ++ "of" ++ sym) ("elements" ++ "of" ++ sym) sym "an" ;
    -- Euclidean space ℝ^k (EuclideanSpace ℝ (Fin k)): its exponent raised, as a power's; the extended nonnegative
    -- reals [0, ∞] (ENNReal).
    TEuclid k = let sym : Str = raised "ℝ" k.s in symbol_ty ("vector in" ++ sym) ("vectors in" ++ sym) sym "a" ;
    TZeroToInfinity = let sym : Str = glue "[" "0" ++ comma ++ glue "∞" "]" in
      symbol_ty ("element" ++ "of" ++ sym) ("elements" ++ "of" ++ sym) sym "an" ;
    -- A sequence is written in words; its symbol T^ℕ never coincides with a function type.
    TSeq t = worded_ty "sequence" "sequences" ("of" ++ t.pl ++ t.compl) (raised t.sym "ℕ") "a" ;
    -- A compound type symbol is always bracketed, so nested types read one way.
    TFinset t = let sym : Str = paren ("Finset" ++ t.sym) in
      worded_ty "finite set" "finite sets" ("of" ++ t.pl ++ t.compl) sym "a" **
        {ref = collection ("finite sets" ++ "of" ++ t.pl ++ t.compl) sym t} ;
    TSet t = let sym : Str = paren ("Set" ++ t.sym) in case t.kind of {
        KVar => {sg = "subset" ; pl = "subsets" ; compl = "of" ++ t.sym ; sym = sym ;
                 bind = "⊆" ++ t.sym ; art = "a" ; ref = "subsets" ++ "of" ++ t.sym ; inner = sym ; has = HasSym ; kind = KOther} ;
        KNat => {sg = "subset" ; pl = "subsets" ; compl = "of" ++ t.sym ; sym = sym ;
                 bind = "⊆" ++ t.sym ; art = "a" ; ref = "subsets" ++ "of" ++ t.sym ; inner = sym ; has = HasSym ; kind = KOther} ;
        _ => worded_ty "set" "sets" ("of" ++ t.pl ++ t.compl) sym "a" **
               {ref = collection ("sets" ++ "of" ++ t.pl ++ t.compl) sym t} } ;
    TList t = let sym : Str = paren ("List" ++ t.sym) in case t.kind of {
        KVar => worded_ty "word" "words" ("over" ++ t.sym) sym "a" ** {ref = "words" ++ "over" ++ t.sym} ;
        _ => worded_ty "list" "lists" ("of" ++ t.pl ++ t.compl) sym "a" **
               {ref = collection ("lists" ++ "of" ++ t.pl ++ t.compl) sym t} } ;
    -- As a domain or codomain it is named in words too: "a function from X to optional elements of Bool".
    TOption t = let sym : Str = paren ("Option" ++ t.sym) in
      worded_ty "optional element" "optional elements" ("of" ++ t.sym) sym "an" **
        {ref = collection ("optional" ++ "elements" ++ "of" ++ t.sym) sym t} ;
    TEquiv a b = worded_ty "bijection" "bijections" ("from" ++ a.pl ++ a.compl ++ "to" ++ plural b)
                   (paren (a.sym ++ "≃" ++ b.sym)) "a" ;
    -- The arrow groups to the right, so only a function type on the left is bracketed: (A → B → C).
    TFun a b = worded_ty "function" "functions" ("from" ++ a.ref ++ "to" ++ b.ref) (paren (a.sym ++ "→" ++ codomain b)) "a" **
                 {kind = KFun ; inner = a.sym ++ "→" ++ codomain b} ;
    TwoDoms a b = {s = a.ref ++ "and" ++ b.ref ; sym = a.sym ++ "→" ++ b.sym} ;
    MoreDoms a ds = {s = a.ref ++ comma ++ ds.s ; sym = a.sym ++ "→" ++ ds.sym} ;
    TFunMany ds b = worded_ty "function" "functions" ("from" ++ ds.s ++ "to" ++ b.ref) (paren (ds.sym ++ "→" ++ codomain b)) "a" **
                 {kind = KFun ; inner = ds.sym ++ "→" ++ codomain b} ;
    TProd a b = worded_ty "pair" "pairs" ("in" ++ a.sym ++ "×" ++ b.sym) (paren (a.sym ++ "×" ++ b.sym)) "a" **
                  {ref = a.sym ++ "×" ++ b.sym ; kind = KProd} ;
    -- A × (B × C) written as one product of tuples, "tuples in A × B × C", as in Lean (× groups to the right); a
    -- product C is written without its brackets too: A × (B × (C₁ × C₂)) is A × B × C₁ × C₂.
    TTuple a b c = let last : Str = case c.kind of { KProd => c.ref ; _ => c.sym } in
                   worded_ty "tuple" "tuples" ("in" ++ a.sym ++ "×" ++ b.sym ++ "×" ++ last)
                     (paren (a.sym ++ "×" ++ b.sym ++ "×" ++ last)) "a" **
                     {ref = a.sym ++ "×" ++ b.sym ++ "×" ++ last ; kind = KProd} ;
    TSum a b = worded_ty "element" "elements" ("of" ++ a.sym ++ "⊕" ++ b.sym) (paren (a.sym ++ "⊕" ++ b.sym)) "an" ;
    TEmbed a b = worded_ty "embedding" "embeddings" ("of" ++ a.sym ++ "into" ++ b.sym) (paren (a.sym ++ "↪" ++ b.sym)) "an" ;
    TLbl l = worded_ty l.s l.pl [] l.s l.art ;
    -- A type constructor applied to terms, such as the type D.chosenFamily: "element of *chosen family*(D)".
    TLblArgs l xs = worded_ty "element" "elements" ("of" ++ glue l.s (paren xs)) (glue l.s (paren xs)) "an" ;
    -- "a *language family* over α": the symbolic form (a type as an argument: "the type *language family* over α")
    -- keeps the words too, so it is never "*language family*(α)". A parameter in words is bracketed, so that nested
    -- types attach one way only: "a *language family* over (words over A)".
    TLblOver l a = worded_ty l.s l.pl ("over" ++ over_param a) (l.s ++ "over" ++ over_sym a) l.art ;
    -- "over A and over B": a second "over", so that "and B" is never read as another domain of a function
    -- ("a function from A and B to C") or another binder.
    TLblOver2 l a b = worded_ty l.s l.pl ("over" ++ over_param a ++ "and" ++ "over" ++ over_param b)
      (l.s ++ "over" ++ over_sym a ++ "and" ++ "over" ++ over_sym b) l.art ;
    OneTy t = {s = t.sym ; c = t.sym ; n = One} ;
    MoreTy t ts = {s = listed t.sym ts ; c = t.sym ++ comma ++ ts.c ; n = Many} ;

    RVar x = x ;
    OneName r = {s = r ; c = r ; n = One} ;
    MoreNames r ns = {s = listed r ns ; c = r ++ comma ++ ns.c ; n = Many} ;

    V x = simple x ;
    NumT n = simple n ;
    LblT l = {s = l.s ; p = Named} ;
    LblApp l xs = applied (glue l.s (paren xs)) ;
    -- A function of one argument with the frame “the {label} of {1}” in Frames.tsv.
    LblOf l x = {s = "the" ++ l.s ++ "of" ++ npObj x ; p = Phrase} ;
    -- Finset.range n. Fin n, a type, is written without the 1: {0, …, n − 1}.
    FinsetRange k = simple (braces ("0" ++ comma ++ "1" ++ comma ++ "…" ++ comma ++ tight k ++ "−" ++ "1")) ;
    Call f xs = applied (glue f (paren xs)) ;
    Diff = infix "∖" ;
    Union = infix "∪" ;
    Inter = infix "∩" ;
    Add = sumOp "+" ;
    Minus = sumOp "−" ;
    Mul = prodOp "·" ;
    Div = quotOp "/" ;
    Pow = powOp ;
    Neg a = {s = glue "−" (tight a) ; p = Negated} ;
    Cast a = simple (glue "↑" (tight a)) ;
    -- Division of natural numbers rounds down: ⌊a / b⌋. Inside the brackets the operands are bracketed as those of /:
    -- ⌊n · (n + 1) / 2⌋ (v0.2: also a product was, ⌊(n · (n + 1)) / 2⌋). ⌊(a / b)⌋ is Floor of a quotient.
    NatDiv a b = simple (glue (glue "⌊" (prodLeft a ++ "/" ++ powSide b)) "⌋") ;
    -- Subtraction of natural numbers stops at 0: (a − b)₊ = max(a − b, 0). Inside its brackets the operands are
    -- bracketed as those of −: (2 · x − 3)₊, (a − (b + c))₊ (v0.2: also (2 · x) and (a + b) were).
    NatSub a b = simple (glue (paren (sumSide a ++ "−" ++ prodSide b)) "₊") ;
    As a t = simple (paren (a.s ++ ":" ++ t.sym)) ;
    Lam x b = simple (paren (x ++ "↦" ++ b.s)) ;
    PVar x = {s = x ; tail = x} ;
    -- A pair whose second part is a pair is one tuple, as in Lean: (a, b, c) is (a, (b, c)) (v0.2: it was written so).
    PPair p q = {s = paren (p.s ++ comma ++ q.tail) ; tail = p.s ++ comma ++ q.tail} ;
    LamPair p q b = simple (paren (paren (p.s ++ comma ++ q.tail) ++ "↦" ++ b.s)) ;
    SetOfPat p q t c = case t.has of {
        HasSym => simple (braces (paren (p.s ++ comma ++ q.tail) ++ t.bind ++ ":" ++ c.s)) ;
        -- "the set of pairs (a, b, c) in ℤ × (ℤ × ℤ)": the type's words say what T is (a label in them too).
        NoSym => described ("the set of" ++ t.pl ++ paren (p.s ++ comma ++ q.tail) ++ t.compl ++ "such that" ++ c.s) } ;
    FilterSetPat p q a c = simple (braces (paren (p.s ++ comma ++ q.tail) ++ "∈" ++ tight a ++ ":" ++ c.s)) ;
    LamPPat p q c = described ("the property" ++ paren (p.s ++ comma ++ q.tail) ++ "↦" ++ c.s) ;
    -- A claim about the parts of t: "with (a, b) = t, P", whose scope ends where a quantifier's would.
    WithPat p q t c = worded "with" "With" (paren (p.s ++ comma ++ q.tail) ++ "=" ++ operand t ++ comma ++ c.s) Quant ;
    FieldVal x = operand x ;
    -- A function whose argument the body does not use shows the argument's type.
    LamTy x t b = simple (paren (x ++ "∈" ++ t.sym ++ "↦" ++ b.s)) ;
    LamP x p = described ("the property" ++ x ++ "↦" ++ p.s) ;
    UsingInst x y = simple (paren (operand x ++ comma ++ "using" ++ operand y)) ;
    UsingInstP p y = atom (paren ("using" ++ operand y ++ "GLUE" ++ ":" ++ p.s)) ;
    LamPTy x t p = described ("the property" ++ x ++ "∈" ++ t.sym ++ "↦" ++ p.s) ;
    -- Braces only over a type with a symbol; otherwise words, so "{i ∈ C : P}" always means a set C.
    SetOfTy x t p = case t.has of {
        HasSym => simple (braces (x ++ t.bind ++ ":" ++ p.s)) ;
        NoSym => described ("the set of" ++ t.pl ++ x ++ t.compl ++ "such that" ++ p.s) } ;
    SetOfOutside x t a p = case t.has of {
        HasSym => simple (braces (x ++ t.bind ++ "∖" ++ tight a ++ ":" ++ p.s)) ;
        NoSym => described ("the set of" ++ t.pl ++ x ++ t.compl ++ "outside" ++ npObj a ++ "such that" ++ p.s) } ;
    FilterSet i a p = simple (braces (i ++ "∈" ++ tight a ++ ":" ++ p.s)) ;
    Pair a b = simple (paren (operand a ++ comma ++ operand b)) ;
    Tuple a b xs = simple (paren (operand a ++ comma ++ operand b ++ comma ++ xs)) ;
    UnitT = simple ("(" ++ "GLUE" ++ ")") ;
    ListNil = simple ("[" ++ "GLUE" ++ "]") ;
    -- A closed phrase: bracketed only next to a label in a frame, like a bare label.
    Univ = {s = "the universal set" ; p = Named} ;
    ListOf xs = simple (glue (glue "[" xs) "]") ;
    -- An element of a subtype, such as C(z) as an element of the range of C.
    Elem a = simple (glue (glue "⟨" (operand a)) "⟩") ;
    -- A finite set where a set is expected.
    FinsetSet a = described ("the set" ++ operand a) ;
    OneArg a = operand a ;
    MoreArgs a xs = operand a ++ comma ++ xs ;

    Mem = relation "∈" ;
    NotMem = relation "∉" ;
    Sub = relation "⊆" ;
    NotSub = relation "⊈" ;
    Eq = relation "=" ;
    Ne = relation "≠" ;
    Le = relation "≤" ;
    Lt = relation "<" ;
    Ge = relation "≥" ;
    Gt = relation ">" ;
    -- "in ℝ, a ≤ b": bracketed in a conjunction like a quantified claim, so that "in ℝ" is not read over the rest.
    InEq t a b = inRel "=" t a b ;
    InNe t a b = inRel "≠" t a b ;
    InLe t a b = inRel "≤" t a b ;
    InLt t a b = inRel "<" t a b ;
    InGe t a b = inRel "≥" t a b ;
    InGt t a b = inRel ">" t a b ;
    LengthAtLeast c n = atom (operand c ++ "has length at least" ++ operand n) ;
    HasLength c n = atom (operand c ++ "has length" ++ operand n) ;
    IsPrefix p w = atom (operand p ++ "is a prefix of" ++ operand w) ;
    ValuesExactly f a = worded "the set of values of" "The set of values of" (f ++ "is exactly" ++ operand a) Atom ;
    ValuesIn f a = worded "every value of" "Every value of" (f ++ "lies in" ++ operand a) Atom ;
    Injective f = atom (f ++ "is injective") ;
    -- The class Infinite as a claim: a type, so "an infinite type".
    InfiniteType x = atom (operand x ++ "is an infinite type") ;
    IsElement x t = atom (operand x ++ "is" ++ t.art ++ t.sg ++ t.compl) ;
    IsLbl x l = case l.v of { Copular => atom (operand x ++ "is" ++ l.s) ; Verb => atom (operand x ++ l.s) } ;
    -- A negation, Denied like "P does not hold": no quantifier follows it ("x is not *finite* for every x ∈ S" could
    -- deny the quantifier), so "for every x ∈ S, x is not *finite*"; after "and" or "or" it is bracketed.
    IsNotLbl x l = case l.v of {
        Copular => denied (operand x ++ "is not" ++ l.s) ;
        Verb => case l.nk of {
          DoesNot => denied (operand x ++ l.neg) ;
          ItIsFalse => worded "it is false that" "It is false that" (operand x ++ l.s) Quant } } ;
    LblHolds l xs = atom (glue l.s (paren xs)) ;
    LblFails l xs = fails (glue l.s (paren xs)) ;
    LblProp l = atom (l.s ++ "holds") ;
    PredLbl l = {s = l.s ; v = l.v ; e = AtLabel} ;
    Preds2 x p q = preds (operand x ++ copula p.v ++ p.s ++ "and" ++ following p q) ;
    Preds3 x p q r = listedPreds (operand x ++ copula p.v ++ p.s ++ comma ++ following p q ++ "and" ++ following q r) ;
    Preds4 x p q r t = listedPreds (operand x ++ copula p.v ++ p.s ++ comma ++ following p q ++ comma ++ following q r ++ "and"
                              ++ following r t) ;
    PredsThen2 x p q s = listedPreds (operand x ++ copula p.v ++ p.s ++ "and" ++ following p q ++ comma ++ "and"
                                ++ rightOf Conj s) ;
    PredsThen3 x p q r s = listedPreds (operand x ++ copula p.v ++ p.s ++ comma ++ following p q ++ "and" ++ following q r
                                  ++ comma ++ "and" ++ rightOf Conj s) ;
    VarHolds f xs = atom (glue f (paren xs)) ;
    VarFails f xs = fails (glue f (paren xs)) ;
    IsCalled g a = atom (operand a ++ "is" ++ g) ;
    IsNotCalled g a = denied (operand a ++ "is" ++ "not" ++ g) ;
    -- "P holds": a bare P after a list of names ("for all propositions x, y and z, y and …") would read as one more name.
    VarProp v = atom (v ++ "holds") ;
    And p q = {s = left p ++ "and" ++ rightOf Conj q ; c = leftC p ++ "and" ++ rightOf Conj q ; k = Conj} ;
    AndThree p q r = {s = left p ++ comma ++ later q ++ "and" ++ later r ;
                      c = leftC p ++ comma ++ later q ++ "and" ++ later r ; k = Listed} ;
    AndFour p q r t = {s = left p ++ comma ++ later q ++ comma ++ later r ++ "and" ++ later t ;
                       c = leftC p ++ comma ++ later q ++ comma ++ later r ++ "and" ++ later t ; k = Listed} ;
    AndFive p q r t u = {s = left p ++ comma ++ later q ++ comma ++ later r ++ comma ++ later t ++ "and" ++ later u ;
                         c = leftC p ++ comma ++ later q ++ comma ++ later r ++ comma ++ later t ++ "and" ++ later u ;
                         k = Listed} ;
    Or p q = {s = left p ++ "or" ++ rightOf Disj q ; c = leftC p ++ "or" ++ rightOf Disj q ; k = Disj} ;
    Iff p q = {s = left p ++ "if and only if" ++ rightOf Cond q ; c = leftC p ++ "if and only if" ++ rightOf Cond q ;
               k = Cond} ;
    Imp p q = worded "if" "If" (left p ++ comma ++ "then" ++ q.s) Cond ;
    ImpNamed h p q = worded "if" "If" (left p ++ paren ("call this assumption" ++ h) ++ comma ++ "then" ++ q.s) Cond ;
    Not p = worded "it is not the case that" "It is not the case that" (denial p) Quant ;
    -- A quantifier follows an atomic claim and precedes any other claim.
    ForallIn x a p = case p.k of {
        Atom => {s = p.s ++ "for every" ++ x ++ "∈" ++ operand a ; c = p.c ++ "for every" ++ x ++ "∈" ++ operand a ;
                 k = Post} ;
        _ => worded "for every" "For every" (x ++ "∈" ++ operand a ++ comma ++ p.s) Quant } ;
    ForallAtLeast x lo p = worded "for every" "For every" (x ++ "≥" ++ operand lo ++ comma ++ p.s) Quant ;
    ForallOne x t p = case p.k of {
        Atom => {s = p.s ++ "for every" ++ bare x t ; c = p.c ++ "for every" ++ bare x t ; k = Post} ;
        _ => worded "for every" "For every" (bare x t ++ comma ++ p.s) Quant } ;
    ForallMany ns t p = worded "for all" "For all" (t.pl ++ ns.s ++ t.compl ++ comma ++ p.s) Quant ;
    ExistsSuch x t p = worded "there is" "There is" (some x t ++ "such that" ++ p.s) (existsKind p.k) ;
    -- "a is the least x ∈ T such that P" (v0.2): it ends with P, as an existential does, and is bracketed alike.
    -- When P is itself "there is … such that …", "for which" keeps two "such that" from following each other.
    IsLeastSuch a x t p = let w : Str = case p.k of { Exist => "for which" ; _ => "such that" } in
                          {s = operand a ++ "is the least" ++ bare x t ++ w ++ p.s ;
                           c = operand a ++ "is the least" ++ bare x t ++ w ++ p.s ; k = existsKind p.k} ;
    IsGreatestSuch a x t p = let w : Str = case p.k of { Exist => "for which" ; _ => "such that" } in
                             {s = operand a ++ "is the greatest" ++ bare x t ++ w ++ p.s ;
                              c = operand a ++ "is the greatest" ++ bare x t ++ w ++ p.s ; k = existsKind p.k} ;
    NoneSuch x t p = worded "there is no" "There is no" (bare x t ++ "such that" ++ p.s) (existsKind p.k) ;
    ExistsMany bs p = worded "there are" "There are" (bs.s ++ "such that" ++ p.s) (existsKind p.k) ;
    ExistsIn x a p = worded "there is" "There is" (x ++ "∈" ++ operand a ++ "such that" ++ p.s) (existsKind p.k) ;
    ExistsGe x lo p = worded "there is" "There is" (x ++ "≥" ++ operand lo ++ "such that" ++ p.s) (existsKind p.k) ;
    ForallBelow x hi p = case p.k of {
        Atom => {s = p.s ++ "for every" ++ x ++ "<" ++ operand hi ; c = p.c ++ "for every" ++ x ++ "<" ++ operand hi ;
                 k = Post} ;
        _ => worded "for every" "For every" (x ++ "<" ++ operand hi ++ comma ++ p.s) Quant } ;
    ExistsBelow x hi p = worded "there is" "There is" (x ++ "<" ++ operand hi ++ "such that" ++ p.s) (existsKind p.k) ;
    Frequently x t p = case p.k of {
        Atom => {s = p.s ++ "for infinitely many" ++ bare x t ; c = p.c ++ "for infinitely many" ++ bare x t ; k = Post} ;
        _ => worded "for infinitely many" "For infinitely many" (bare x t ++ comma ++ p.s) Quant } ;
    -- Along Filter.atTop: for every large enough x.
    Eventually x t p = worded "for all sufficiently large" "For all sufficiently large" (bare x t ++ comma ++ p.s) Quant ;
    TendstoTop x t b = atom (relSide b ++ "→" ++ "∞" ++ "as" ++ x ++ "→" ++ "∞" ++ "in" ++ t.sym) ;
    InTendstoTop u x t b = worded "in" "In" (u.sym ++ comma ++ relSide b ++ "→" ++ "∞" ++ "as" ++ x ++ "→" ++ "∞" ++ "in"
                                             ++ t.sym) Quant ;
    -- The limit a in the topology of b's type (nhds a).
    TendstoNhdsTop x t b a = atom (relSide b ++ "→" ++ relSide a ++ "as" ++ x ++ "→" ++ "∞" ++ "in" ++ t.sym) ;
    -- Along the almost-everywhere filter of μ: P holds outside a set of μ-measure 0.
    AlmostEvery x t m p = worded "for almost every" "For almost every" (bare x t ++ "under" ++ operand m ++ comma ++ p.s) Quant ;
    -- Little o along Filter.atTop: for every ε > 0, ‖a‖ ≤ ε ‖b‖ for all sufficiently large x (not "a / b → 0",
    -- which differs where b = 0). "o" is a reserved name, so o( ) is never a variable applied.
    LittleOTop x t a b = atom (relSide a ++ "=" ++ glue "o" (paren b.s) ++ "as" ++ x ++ "→" ++ "∞" ++ "in" ++ t.sym) ;
    ConstFun c = described ("the" ++ "constant" ++ "function" ++ npObj c) ;
    FunUpdate g a b = simple (paren (operand g ++ "with" ++ operand a ++ "sent to" ++ operand b)) ;
    Iterate g k x = simple (paren (operand g ++ "applied" ++ operand k ++ "times to" ++ operand x)) ;
    PairFst p = described ("the first component of" ++ npObj p) ;
    PairSnd p = described ("the second component of" ++ npObj p) ;
    ListRange k = simple (glue (glue "[" ("0" ++ comma ++ "1" ++ comma ++ "…" ++ comma ++ tight k ++ "−" ++ "1")) "]") ;
    ListMap x xs b = described ("the list of" ++ npObj b ++ "for the entries" ++ x ++ "of" ++ npObj xs) ;

    -- General notation.
    -- The real part of a complex number.
    RePart x = simple (glue "Re" (paren (operand x))) ;
    BoolOr = boolOp "∨" BOr ;
    BoolAnd = boolOp "∧" BAnd ;
    BoolNot a = {s = glue "¬" (notSide a) ; p = BNot} ;
    -- A function-like object applied to arguments (DFunLike.coe). An application f(x)(y) reads as
    -- written; any other function is bracketed, so that it never reads like f(x) for a variable f.
    Apply f xs = case f.p of { Applied => applied (glue f.s (paren xs)) ;
                               _ => applied (glue (paren f.s) (paren xs)) } ;
    -- A type used as a term: "the type T". As an argument of an application it is written by its
    -- symbol, as in *span*(ℂ, S); elsewhere "ℝ" alone would read like the set in "x ∈ ℝ".
    TyT t = described ("the type" ++ t.sym) ;
    OneTyArg t = tyArg t ;
    MoreTyArgs t xs = tyArg t ++ comma ++ xs ;
    SMul = infix "•" ;
    Mod = infix "mod" ;
    Dvd = relation "∣" ;
    ModEq n a b = atom (operand a ++ "≡" ++ operand b ++ paren ("mod" ++ operand n)) ;
    Card a = simple (glue "#" (tight a)) ;
    Norm a = simple (glue (glue "‖" (operand a)) "‖") ;
    Abs a = simple (glue (glue "|" (operand a)) "|") ;
    Sqrt a = simple (glue "√" (tight a)) ;
    Max a b = applied (glue "max" (paren (operand a ++ comma ++ operand b))) ;
    Min a b = applied (glue "min" (paren (operand a ++ comma ++ operand b))) ;
    Append = infix (glue "+" "+") ;   -- two tokens, as the reader splits the saved text
    -- Compound, so that ↑(x⁻¹) and (↑x)⁻¹ read differently.
    -- "⁻¹" is two tokens for the tokenizer (⁻ is a symbol, ¹ a word character).
    Inv a = {s = glue (glue (tight a) "⁻") "¹" ; p = Infix} ;
    Sup x t b = described ("the supremum of" ++ npObj b ++ "over all" ++ bare x t) ;
    SupIn x a b = described ("the supremum of" ++ npObj b ++ "over all" ++ x ++ "∈" ++ operand a) ;
    SetOfIn x a p = described ("the set of" ++ x ++ "∈" ++ operand a ++ "such that" ++ p.s) ;
    Image f a = described ("the image of" ++ npObj a ++ "under" ++ npObj f) ;
    TopT = simple "⊤" ;
    -- The instance argument [Fact P].
    AssumeFact p d = sentence KLet ("Assume the fact that" ++ p.s) d ;
    -- Finite sums and products: over a finite set s, or over all elements of a finite type.
    FinSum x s b = described ("the sum of" ++ npObj b ++ "over all" ++ x ++ "∈" ++ operand s) ;
    FinProd x s b = described ("the product of" ++ npObj b ++ "over all" ++ x ++ "∈" ++ operand s) ;
    FinSumAll x t b = described ("the sum of" ++ npObj b ++ "over all" ++ every x t) ;
    -- The lower Lebesgue integral of a function with values in [0, ∞] (possibly ∞), against the measure μ.
    -- ∫⁻ is two tokens to the tokenizer (∫, then the raised minus), as ⁻¹ is.
    LowerIntegral x t m b = described (glue "∫" "⁻" ++ bare x t ++ comma ++ operand b ++ glue "∂" (tight m)) ;
    FinProdAll x t b = described ("the product of" ++ npObj b ++ "over all" ++ every x t) ;
    FinSup x s b = described ("the maximum of" ++ npObj b ++ "over all" ++ x ++ "∈" ++ operand s) ;
    FinInf x s b = described ("the minimum of" ++ npObj b ++ "over all" ++ x ++ "∈" ++ operand s) ;
    FinSupAll x b = described ("the maximum of" ++ npObj b ++ "over all" ++ x) ;
    FinInfAll x b = described ("the minimum of" ++ npObj b ++ "over all" ++ x) ;
    -- The condition is bracketed unless it is atomic, so that ", or 0 …" cannot be read into a binder that ends it.
    FinSupAllWhere x p b = described ("the maximum of" ++ npObj b ++ "over all" ++ x ++ "such that" ++ left p
                                      ++ comma ++ "or 0 if there is none") ;
    FinSupAllWhere2 x y p b = described ("the maximum of" ++ npObj b ++ "over all" ++ x ++ "and" ++ y ++ "such that"
                                         ++ left p ++ comma ++ "or 0 if there are none") ;
    FinSupAllWhere3 x y z p b = described ("the maximum of" ++ npObj b ++ "over all" ++ x ++ comma ++ y ++ "and" ++ z
                                           ++ "such that" ++ left p ++ comma ++ "or 0 if there are none") ;
    EqTrueWhen t p = {s = operand t ++ "=" ++ "*" ++ "GLUE" ++ "true" ++ "GLUE" ++ "*" ++ "exactly when" ++ rightOf Cond p ;
                      c = operand t ++ "=" ++ "*" ++ "GLUE" ++ "true" ++ "GLUE" ++ "*" ++ "exactly when" ++ rightOf Cond p ;
                      k = Cond} ;
    CardWhere x t p = described ("the number of" ++ every x t ++ "such that" ++ p.s) ;
    CardWherePat a b t p = described ("the number of" ++ every (paren (a.s ++ comma ++ b.tail)) t ++ "such that" ++ p.s) ;
    LetFinType x d = sentence KLet ("Let" ++ x ++ "be" ++ "a" ++ "finite" ++ "type") d ;
    LetFinTypeTwo x y d = sentence KLet ("Let" ++ x ++ "and" ++ y ++ "be" ++ "finite" ++ "types") d ;
    LetTypeThat x c d = sentence KLet ("Let" ++ x ++ "be" ++ "a" ++ "type" ++ "that" ++ "is" ++ c) d ;
    LetFinTypeThat x c d = sentence KLet ("Let" ++ x ++ "be" ++ "a" ++ "finite" ++ "type" ++ "that" ++ "is" ++ c) d ;
    -- Mathlib's way of saying "a real inner product space" (a normed group with an inner product over ℝ), in its words.
    LetInnerSpace x d = sentence KLet ("Let" ++ x ++ "be" ++ "a" ++ "real" ++ "inner" ++ "product" ++ "space") d ;
    LetFinInnerSpace x d = sentence KLet ("Let" ++ x ++ "be" ++ "a" ++ "finite-dimensional" ++ "real" ++ "inner" ++ "product" ++ "space") d ;
    LetFinTypeDecEq x d = sentence KLet ("Let" ++ x ++ "be" ++ "a" ++ "finite" ++ "type" ++ "with" ++ "decidable"
                                         ++ "equality") d ;
    FintypeCard t = described ("the number of elements of" ++ t.sym) ;
    SingletonT a = simple (braces (operand a)) ;
    BotT = simple "⊥" ;
    Comp = infix "∘" ;
    ComplT a = described ("the complement of" ++ npObj a) ;
    -- A dependent function type (w : T) → U(w).
    TPi x t u = worded_ty "function" "functions" ("assigning to each" ++ bare x t ++ u.art ++ u.sg ++ u.compl)
      (paren (paren (x ++ ":" ++ t.sym) ++ "→" ++ u.sym)) "a" ** {kind = KFun} ;
    TPiClass x t l u = worded_ty "function" "functions"
      ("assigning to each" ++ bare x t ++ "that is" ++ l.s ++ comma ++ u.art ++ u.sg ++ u.compl)
      (paren (paren (x ++ ":" ++ t.sym) ++ "→" ++ "[" ++ l.s ++ x ++ "]" ++ "→" ++ u.sym)) "a" ** {kind = KFun} ;
    -- A family of instance arguments [∀ w : T, C X].
    -- A label that begins with a verb ("*is level*", "*has* …") takes no "is" of its own, as in AssumeClass.
    AssumeClassEvery x t a l d = case l.v of {
      Copular => sentence KLet ("Assume that" ++ operand a ++ "is" ++ l.s ++ "for every" ++ bare x t) d ;
      Verb => sentence KLet ("Assume that" ++ operand a ++ l.s ++ "for every" ++ bare x t) d } ;
    AssumeClassEveryOver x t l xs d = sentence KLet ("Assume that" ++ glue l.s (paren xs) ++ "for every" ++ bare x t) d ;
    IfThenElse p a b = simple (paren (operand a ++ "if" ++ condition p ++ comma ++ "and" ++ operand b ++ "otherwise")) ;
    IfElseCases p a b = simple (paren (operand a ++ "if" ++ condition p ++ comma ++ "and" ++ "otherwise" ++ operand b)) ;
    EntryCases xs k b v w = simple (paren (operand v ++ "if" ++ b ++ "is" ++ "the" ++ "entry" ++ "of" ++ operand xs ++
      "at" ++ "position" ++ operand k ++ comma ++ "and" ++ operand w ++ "if" ++ operand xs ++ "has" ++ "no" ++ "entry" ++
      "at" ++ "position" ++ operand k)) ;
    CaseOf p v = {p = operand p ; v = operand v} ;
    Match1 t c1 = simple (paren (c1.v ++ comma ++ "where" ++ operand t ++ "=" ++ c1.p)) ;
    Match2 t c1 c2 =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ "and" ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p)) ;
    Match3 t c1 c2 c3 =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p ++ comma ++ "and" ++ c3.v ++ "if" ++ operand t ++ "=" ++ c3.p)) ;
    Match4 t c1 c2 c3 c4 =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p ++ comma ++ c3.v ++ "if" ++ operand t ++ "=" ++ c3.p ++ comma ++ "and" ++ c4.v ++ "if" ++ operand t ++ "=" ++ c4.p)) ;
    Match5 t c1 c2 c3 c4 c5 =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p ++ comma ++ c3.v ++ "if" ++ operand t ++ "=" ++ c3.p ++ comma ++ c4.v ++ "if" ++ operand t ++ "=" ++ c4.p ++ comma ++ "and" ++ c5.v ++ "if" ++ operand t ++ "=" ++ c5.p)) ;
    Match6 t c1 c2 c3 c4 c5 c6 =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p ++ comma ++ c3.v ++ "if" ++ operand t ++ "=" ++ c3.p ++ comma ++ c4.v ++ "if" ++ operand t ++ "=" ++ c4.p ++ comma ++ c5.v ++ "if" ++ operand t ++ "=" ++ c5.p ++ comma ++ "and" ++ c6.v ++ "if" ++ operand t ++ "=" ++ c6.p)) ;
    MatchElse2 t c1 v =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ "and" ++ operand v ++ "in" ++ "all" ++ "other" ++ "cases")) ;
    MatchElse3 t c1 c2 v =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p ++ comma ++ "and" ++ operand v ++ "in" ++ "all" ++ "other" ++ "cases")) ;
    MatchElse4 t c1 c2 c3 v =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p ++ comma ++ c3.v ++ "if" ++ operand t ++ "=" ++ c3.p ++ comma ++ "and" ++ operand v ++ "in" ++ "all" ++ "other" ++ "cases")) ;
    MatchElse5 t c1 c2 c3 c4 v =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p ++ comma ++ c3.v ++ "if" ++ operand t ++ "=" ++ c3.p ++ comma ++ c4.v ++ "if" ++ operand t ++ "=" ++ c4.p ++ comma ++ "and" ++ operand v ++ "in" ++ "all" ++ "other" ++ "cases")) ;
    MatchElse6 t c1 c2 c3 c4 c5 v =
      simple (paren (c1.v ++ "if" ++ operand t ++ "=" ++ c1.p ++ comma ++ c2.v ++ "if" ++ operand t ++ "=" ++ c2.p ++ comma ++ c3.v ++ "if" ++ operand t ++ "=" ++ c3.p ++ comma ++ c4.v ++ "if" ++ operand t ++ "=" ++ c4.p ++ comma ++ c5.v ++ "if" ++ operand t ++ "=" ++ c5.p ++ comma ++ "and" ++ operand v ++ "in" ++ "all" ++ "other" ++ "cases")) ;

    -- v0.2.
    TRat = symbol_ty "rational number" "rational numbers" "ℚ" "a" ;
    -- The nonnegative reals as an interval, like [0, ∞] (TZeroToInfinity); the positive natural numbers ℕ⁺.
    TNonnegReal = symbol_ty "nonnegative real number" "nonnegative real numbers" (glue "[" "0" ++ comma ++ glue "∞" ")") "a" ;
    TPosNat = symbol_ty "positive natural number" "positive natural numbers" (raised "ℕ" "+") "a" ;
    -- "Let x ∈ ℕ be 16."; a type without a symbol: "Let b be a Boolean equal to v."
    LetTyBe x t v d = case t.has of {
      HasSym => sentence KLet ("Let" ++ x ++ t.bind ++ "be" ++ v.s) d ;
      NoSym => sentence KLet ("Let" ++ x ++ "be" ++ t.art ++ t.sg ++ t.compl ++ "equal" ++ "to" ++ v.s) d } ;
    -- Each compound condition is bracketed, so "with P and Q" is two conditions and "with (P and Q)" one.
    OneCond p = {s = left p ; a = left p ; n = One} ;
    MoreConds p cs = {s = listed (left p) cs ; a = left p ++ "and" ++ cs.a ; n = Many} ;
    ExistsWith x t cs p = worded "there is" "There is" (some x t ++ "with" ++ cs.s ++ "such that" ++ p.s) (existsKind p.k) ;
    ExistsManyWith bs cs p = worded "there are" "There are" (bs.s ++ "with" ++ cs.s ++ "such that" ++ p.s) (existsKind p.k) ;
    -- ⌊(a / b)⌋ keeps its brackets: ⌊a / b⌋ is the division of natural numbers (NatDiv).
    Floor x = simple (glue (glue "⌊" (case x.p of { Quot | NegQuot => paren x.s ; _ => x.s })) "⌋") ;
    Ceil x = simple (glue (glue "⌈" x.s) "⌉") ;
    -- n!, (n + 1)!, and (n!)! rather than n!!, which reads as the double factorial. It binds like a power: a product
    -- does not bracket it, (n + 1) · n!, but an operator before it does, √(n!) and #(n!), so that √n! is only (√n)!.
    Factorial n = {s = glue (tight n) "!" ; p = Power} ;
    Choose n k = simple (paren (operand n ++ "choose" ++ operand k)) ;
    -- The base is bracketed unless it is a name or a numeral: log_(f(y))(x), since log_f(y)(x) would also be
    -- log_f(y) applied to x.
    Logb b x = {s = glue (sub "log" (case b.p of { Simple => b.s ; _ => paren b.s })) (paren (operand x)) ; p = Applied} ;
    ImPart x = simple (glue "Im" (paren (operand x))) ;
    -- "the closed interval [a, b]", not "[a, b]", which is a list of two entries (ListOf). The brackets end the phrase.
    IntervalCC a b = simple ("the" ++ "closed" ++ "interval" ++ glue (glue "[" (operand a ++ comma ++ operand b)) "]") ;
    IntervalCO a b = simple ("the" ++ "interval" ++ glue (glue "[" (operand a ++ comma ++ operand b)) ")") ;
    IntervalOC a b = simple ("the" ++ "interval" ++ glue (glue "(" (operand a ++ comma ++ operand b)) "]") ;
    IntervalOO a b = simple ("the" ++ "open" ++ "interval" ++ paren (operand a ++ comma ++ operand b)) ;
    SetLit a xs = simple (braces (operand a ++ comma ++ xs)) ;
    Preimage f a = described ("the preimage of" ++ npObj a ++ "under" ++ npObj f) ;
    -- Not P(x), which is a function P applied (a polynomial is not one in Lean), and not P′, which a variable's name
    -- may end with. Each ends in a simple term, like “the *label* of x” (LblOf). The value is bracketed beside a
    -- relation, "(the value of P at x) = 0": unbracketed, a reader may take "at x = 0" together, the value of P at the
    -- point x = 0. Only there
    -- (Valued, relSide): as an argument or inside |…| it stays as it was, *floor*(the value of P at x).
    PolyEval x p = {s = "the value of" ++ npObj p ++ "at" ++ npObj x ; p = Valued} ;
    PolyCoeff p k = {s = "the coefficient of degree" ++ npObj k ++ "in" ++ npObj p ; p = Phrase} ;
    PolyDeriv p = {s = "the derivative of" ++ npObj p ; p = Phrase} ;

    -- Guarded quantifiers, shared comparisons and chains.
    -- "for every x ∈ ℝ with x ≠ 0, P", also after a claim of one clause: "P for every x ∈ ℝ with x ≠ 0" left x unbound
    -- to the end of a long P, which blind comparisons judged worse.
    -- The conditions are joined by "and" alone, so that the first comma ends them: with a comma list, "with A, B and C,
    -- P, Q and R" would also be one condition A and the claim "B and C, P, Q and R".
    ForallWith x t cs p = worded "for every" "For every" (bare x t ++ "with" ++ cs.a ++ comma ++ p.s) Quant ;
    CmpLt b = {s = "<" ++ operand b} ;
    CmpLe b = {s = "≤" ++ operand b} ;
    CmpGt b = {s = ">" ++ operand b} ;
    CmpGe b = {s = "≥" ++ operand b} ;
    CmpNe b = {s = "≠" ++ operand b} ;
    CmpMem b = {s = "∈" ++ operand b} ;
    EachTwo x y c = {s = x ++ comma ++ y ++ c.s} ;
    EachMore x e = {s = x ++ comma ++ e.s} ;
    -- A conjunction, like the predicates of one subject: bracketed as the left operand of "and", so that "x, y > 0
    -- and P" is only EachAnd, whose Lean groups to the right as ∧ does.
    AllEach e = preds e.s ;
    EachAnd e p = preds (e.s ++ "and" ++ rightOf Conj p) ;
    Chain a c d = preds (operand a ++ c.s ++ d.s) ;
    ChainAnd a c d p = preds (operand a ++ c.s ++ d.s ++ "and" ++ rightOf Conj p) ;
    -- {0, 1, …, m}: Finset.range (m + 1). A compound m is bracketed, so {0, 1, …, (k − 1)} is not FinsetRange k.
    FinsetRangeUpTo m = simple (braces ("0" ++ comma ++ "1" ++ comma ++ "…" ++ comma ++ tight m)) ;
    ListRangeUpTo m = simple (glue (glue "[" ("0" ++ comma ++ "1" ++ comma ++ "…" ++ comma ++ tight m)) "]") ;
    FinSumIcc x t a b f = described ("the sum of" ++ npObj f ++ "over all" ++ bare x t ++ "with" ++ operand a ++ "≤" ++ x
                                     ++ "≤" ++ operand b) ;
    FinProdIcc x t a b f = described ("the product of" ++ npObj f ++ "over all" ++ bare x t ++ "with" ++ operand a ++ "≤"
                                      ++ x ++ "≤" ++ operand b) ;

}
