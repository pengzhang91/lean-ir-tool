-- Lean interpretation. The output is a closed proposition for #check_statement.
-- Hypotheses are bound as `∀ (_ : P), …` so that a later `by assumption` can supply a
-- proof argument that the English leaves implicit; by proof irrelevance the kernel does not distinguish proofs.
-- A label stands for its Lean constant; implicit arguments are left to elaboration.
concrete IRLean of IR = {
  lincat
    Doc, Outline, Concl, Items, Prop, Term, Ty, TyArgs, Var, Lbl, Numeral, Ref, ClassAdj, Case, Val, Made = Str ;
    Names = {c, sp : Str} ;
    -- s: arguments of an application; c: the same, separated by commas, for a list literal.
    Args = {s, c : Str} ;
    Binds = Str ;
    -- ex: the conditions after ∃ x, as ∃ (_ : P), …; all: after ∀ x, as ∀ (_ : P), ….
    Conds = {ex, all : Str} ;
    -- A comparison without its left side: the relation and the right side apart, for a chain a < b ≤ c.
    Cmp = {op, b : Str} ;
    -- s: the conjunction of the comparisons; c: the comparison that each variable makes.
    Each = {s : Str ; c : {op, b : Str}} ;
    -- A predicate is its application with a hole for the subject: lhs ++ subject ++ rhs.
    Pred = {lhs, rhs : Str} ;
    TyUs = Str ;
    Doms = Str ;
    -- A pattern is the λs that take its components, around the body: Function.uncurry for each pair; s is the pattern
    -- itself, (a, b, c), and tail, for the second part of a pair, its parts without brackets (v0.2).
    Pat = {opening, closing, s, tail : Str} ;
  oper
    par : Str -> Str = \s -> "(" ++ s ++ ")" ;
    hyp : Str -> Str -> Str = \p,d -> "∀ ( _ :" ++ p ++ ") ," ++ d ;
    op : Str -> Str -> Str -> Str = \o,a,b -> par (a ++ o ++ b) ;
  lin
    Reading d = d ;

    LetTy x t d = "∀ (" ++ x ++ ":" ++ t ++ ") ," ++ d ;
    LetMany ns t d = "∀ (" ++ ns.sp ++ ":" ++ t ++ ") ," ++ d ;
    LetTypesIn ts d = "∀" ++ ts ++ "," ++ d ;
    TwoTyU x u y v = "(" ++ x ++ ":" ++ "Type" ++ u ++ ")" ++ "(" ++ y ++ ":" ++ "Type" ++ v ++ ")" ;
    MoreTyU x u r = "(" ++ x ++ ":" ++ "Type" ++ u ++ ")" ++ r ;
    LetTyWith x t p d = "∀ (" ++ x ++ ":" ++ t ++ ") ," ++ hyp p d ;
    -- The equation's type is written, so that the λ's variables take their types from f's.
    LetFunDef f t xs b d = "∀ (" ++ f ++ ":" ++ t ++ ") ," ++ hyp ("@Eq" ++ t ++ f ++ par ("fun" ++ xs.sp ++ "=>" ++ b)) d ;
    CallIf g x t q d = "∀ (" ++ g ++ ": (" ++ t ++ "→ Prop ) ) ," ++ hyp ("∀ (" ++ x ++ ":" ++ t ++ ") ," ++ par (g ++ x ++ "↔" ++ q)) d ;
    LetIn x a d = "∀" ++ x ++ "∈" ++ a ++ "," ++ d ;
    LetInWith x a p d = "∀" ++ x ++ "∈" ++ a ++ "," ++ hyp p d ;
    -- "Let t ≥ T" binds a natural number.
    LetGe x lo d = "∀ (" ++ x ++ ": ℕ ) ," ++ hyp (lo ++ "≤" ++ x) d ;
    LetGeWith x lo p d = "∀ (" ++ x ++ ": ℕ ) ," ++ hyp (lo ++ "≤" ++ x) (hyp p d) ;
    AssumeDecEq a d = "∀ [ DecidableEq" ++ a ++ "] ," ++ d ;
    AssumeInfinite a d = "∀ [ Infinite" ++ a ++ "] ," ++ d ;
    AssumeClass a l d = "∀ [" ++ l ++ a ++ "] ," ++ d ;
    AssumeClassTwo a b l d = "∀ [" ++ l ++ a ++ "] , ∀ [" ++ l ++ b ++ "] ," ++ d ;
    AssumeClassThree a b c l d = "∀ [" ++ l ++ a ++ "] , ∀ [" ++ l ++ b ++ "] , ∀ [" ++ l ++ c ++ "] ," ++ d ;
    AssumeClassTwoNoun a b l d = "∀ [" ++ l ++ a ++ "] , ∀ [" ++ l ++ b ++ "] ," ++ d ;
    AssumeClassThreeNoun a b c l d = "∀ [" ++ l ++ a ++ "] , ∀ [" ++ l ++ b ++ "] , ∀ [" ++ l ++ c ++ "] ," ++ d ;
    AssumeIsTwo a x y d = "∀ [" ++ x ++ a ++ "] , ∀ [" ++ y ++ a ++ "] ," ++ d ;
    AssumeIsThree a x y z d = "∀ [" ++ x ++ a ++ "] , ∀ [" ++ y ++ a ++ "] , ∀ [" ++ z ++ a ++ "] ," ++ d ;
    ClassLbl l = l ;
    ClassNoun l = l ;
    AssumeClassNoun a l d = "∀ [" ++ l ++ a ++ "] ," ++ d ;
    ClassInfinite = "Infinite" ;
    AssumeClassOver l ts d = "∀ [" ++ l ++ ts ++ "] ," ++ d ;
    Define x v d = "let" ++ x ++ ":=" ++ v ++ ";" ++ d ;
    DefineTy x t v d = "let" ++ x ++ ":" ++ t ++ ":=" ++ v ++ ";" ++ d ;
    Suppose p d = hyp p d ;
    SupposeNamed h p d = "∀ (" ++ h ++ ":" ++ p ++ ") ," ++ d ;
    ThereIs x t ns d = "depends_only% [" ++ ns.c ++ "] ( ∃" ++ x ++ ":" ++ t ++ "," ++ d ++ ")" ;
    ThereIsFree x t d = "( ∃" ++ x ++ ":" ++ t ++ "," ++ d ++ ")" ;
    ThereAre bs ns d = "depends_only% [" ++ ns.c ++ "] (" ++ bs ++ d ++ ")" ;
    ThereAreFree bs d = "(" ++ bs ++ d ++ ")" ;
    OneBind x t = "∃" ++ x ++ ":" ++ t ++ "," ;
    MoreBinds x t bs = "∃" ++ x ++ ":" ++ t ++ "," ++ bs ;
    ManyBind x ns t = "∃" ++ x ++ ns.sp ++ ":" ++ t ++ "," ;
    ManyBinds x ns t bs = "∃" ++ x ++ ns.sp ++ ":" ++ t ++ "," ++ bs ;

    FactNamed h p d = "( ∃ (" ++ h ++ ":" ++ p ++ ") ," ++ d ++ ")" ;
    Then c = c ;
    Claim p = p ;
    Obtain t = t ;
    Make x t = par ("IRStatement.Glossary.IsElement" ++ t ++ x) ;
    MadeTerm x = x ;
    Finally p = p ;
    Also p c = par p ++ "∧" ++ par c ;
    AllHold xs = xs ;
    Equivalent a b = par a ++ "↔" ++ par b ;
    EitherOr a b = par a ++ "∨" ++ par b ;
    ExactlyOne p q = par (par p ++ "∧ ¬" ++ par q) ++ "∨" ++ par ("¬" ++ par p ++ "∧" ++ par q) ;
    ByDefinitionThen p d = par p ++ "↔" ++ par d ;
    ByDefinitionConcl c = c ;
    ByDefinitionMax t x xs v = par (t ++ "= ( Finset.sup Finset.univ ( fun" ++ x ++ "=> if ir_h :" ++ par xs ++ "then" ++ v
                                    ++ "else ( 0 : Nat ) ) )") ;
    ByDefinitionMax2 t x y xs v = par (t ++ "= ( Finset.sup Finset.univ ( fun" ++ x ++ "=> Finset.sup Finset.univ ( fun"
                                       ++ y ++ "=> if ir_h :" ++ par xs ++ "then" ++ v ++ "else ( 0 : Nat ) ) ) )") ;
    ByDefinitionMax3 t x y z xs v = par (t ++ "= ( Finset.sup Finset.univ ( fun" ++ x ++ "=> Finset.sup Finset.univ ( fun"
                                         ++ y ++ "=> Finset.sup Finset.univ ( fun" ++ z ++ "=> if ir_h :" ++ par xs
                                         ++ "then" ++ v ++ "else ( 0 : Nat ) ) ) ) )") ;
    DefinedType a b = par (a ++ "=" ++ b) ;
    DefinedTypeArgs l xs b = par (par (l ++ xs.s) ++ "=" ++ b) ;
    OneItem o = o ;
    MoreItems o xs = par o ++ "∧" ++ par xs ;

    TNat = "ℕ" ;
    TReal = "ℝ" ;
    TInt = "ℤ" ;
    TComplex = "ℂ" ;
    TBool = "Bool" ;
    TProp = "Prop" ;
    TType = "Type _" ;
    TType0 = "Type" ;
    TTypeU u = par ("Type" ++ u) ;
    TProof p = par p ;
    TSort = "Sort _" ;
    TVar a = a ;
    TVarApp x xs = par (x ++ xs.s) ;
    TMember a = par ("↥" ++ a) ;
    TFin k = par ("Fin" ++ k) ;
    TEuclid k = par ("EuclideanSpace ℝ ( Fin" ++ k ++ ")") ;
    TZeroToInfinity = "ENNReal" ;
    TFinUpTo m = par ("Fin" ++ par (m ++ "+ 1")) ;
    TSeq t = "( ℕ →" ++ t ++ ")" ;
    TFinset t = "( Finset" ++ t ++ ")" ;
    TSet t = "( Set" ++ t ++ ")" ;
    TList t = "( List" ++ t ++ ")" ;
    TOption t = "( Option" ++ t ++ ")" ;
    TEquiv a b = "(" ++ a ++ "≃" ++ b ++ ")" ;
    TFun a b = "(" ++ a ++ "→" ++ b ++ ")" ;
    TwoDoms a b = a ++ "→" ++ b ;
    MoreDoms a ds = a ++ "→" ++ ds ;
    TFunMany ds b = "(" ++ ds ++ "→" ++ b ++ ")" ;
    TProd a b = "(" ++ a ++ "×" ++ b ++ ")" ;
    TTuple a b c = "(" ++ a ++ "× (" ++ b ++ "×" ++ c ++ "))" ;
    TSum a b = "(" ++ a ++ "⊕" ++ b ++ ")" ;
    TEmbed a b = "(" ++ a ++ "↪" ++ b ++ ")" ;
    TLbl l = l ;
    TLblArgs l xs = par (l ++ xs.s) ;
    TLblOver l a = par (l ++ a) ;
    TLblOver2 l a b = par (l ++ a ++ b) ;
    OneTy t = t ;
    MoreTy t ts = t ++ ts ;

    RVar x = x ;
    OneName r = {c = r ; sp = r} ;
    MoreNames r ns = {c = r ++ "," ++ ns.c ; sp = r ++ ns.sp} ;

    V x = x ;
    NumT n = n ;
    LblT l = l ;
    LblApp l xs = par (l ++ xs.s) ;
    LblOf l x = par (l ++ x) ;
    FinsetRange k = par ("Finset.range" ++ k) ;
    Call f xs = par (f ++ xs.s) ;
    Diff = op "\\" ;
    Union = op "∪" ;
    Inter = op "∩" ;
    Add = op "+" ;
    Minus = op "-" ;
    Mul = op "*" ;
    Div = op "/" ;
    Pow = op "^" ;
    Neg a = par ("-" ++ a) ;
    Cast a = par ("↑" ++ a) ;
    -- The ascription makes the division or subtraction one of natural numbers.
    NatDiv a b = par ("IRStatement.natDiv" ++ a ++ b) ;
    NatSub a b = par ("IRStatement.natSub" ++ a ++ b) ;
    -- Lean converts X to T where its type is another.
    As a t = par (a ++ ":" ++ t) ;
    Lam x b = par ("fun" ++ x ++ "=>" ++ b) ;
    PVar x = {opening = "(fun" ++ x ++ "=>" ; closing = ")" ; s = x ; tail = x} ;
    PPair p q = {opening = "(Function.uncurry" ++ p.opening ++ q.opening ; closing = q.closing ++ p.closing ++ ")" ;
                 s = "(" ++ p.s ++ "," ++ q.tail ++ ")" ; tail = p.s ++ "," ++ q.tail} ;
    LamPair p q b = "(Function.uncurry" ++ p.opening ++ q.opening ++ b ++ q.closing ++ p.closing ++ ")" ;
    -- Mathlib's set-builder notation with a pattern is {x : T | match x with | (a, b) => P}; `fun (a, b) => P` is
    -- fun x => match x with | (a, b) => P.
    SetOfPat p q t c = "{ (" ++ p.s ++ "," ++ q.tail ++ ") :" ++ t ++ "|" ++ c ++ "}" ;
    FilterSetPat p q a c = par ("Finset.filter ( fun (" ++ p.s ++ "," ++ q.tail ++ ") =>" ++ c ++ ")" ++ a) ;
    LamPPat p q c = par ("fun (" ++ p.s ++ "," ++ q.tail ++ ") =>" ++ c) ;
    WithPat p q t c = par ("match" ++ t ++ "with | (" ++ p.s ++ "," ++ q.tail ++ ") =>" ++ c) ;
    IsLeastSuch a x t p = par ("IsLeast {" ++ x ++ ":" ++ t ++ "|" ++ p ++ "}" ++ a) ;
    IsGreatestSuch a x t p = par ("IsGreatest {" ++ x ++ ":" ++ t ++ "|" ++ p ++ "}" ++ a) ;
    FieldVal x = x ;
    LamTy x t b = par ("fun (" ++ x ++ ":" ++ t ++ ") =>" ++ b) ;
    LamP x p = par ("fun" ++ x ++ "=>" ++ p) ;
    UsingInst x y = par ("letI := " ++ y ++ ";" ++ x) ;
    UsingInstP p y = par ("letI := " ++ y ++ ";" ++ p) ;
    LamPTy x t p = par ("fun (" ++ x ++ ":" ++ t ++ ") =>" ++ p) ;
    SetOfTy x t p = "{" ++ x ++ ":" ++ t ++ "|" ++ p ++ "}" ;
    SetOfOutside x t a p = "{" ++ x ++ ":" ++ t ++ "| (" ++ x ++ "∉" ++ a ++ ") ∧" ++ par p ++ "}" ;
    FilterSet i a p = par ("Finset.filter ( fun" ++ i ++ "=>" ++ p ++ ")" ++ a) ;
    Pair a b = "(" ++ a ++ "," ++ b ++ ")" ;
    Tuple a b xs = "(" ++ a ++ "," ++ b ++ "," ++ xs.c ++ ")" ;
    UnitT = "()" ;
    ListNil = "[]" ;
    Univ = "Set.univ" ;
    ListOf xs = "[" ++ xs.c ++ "]" ;
    -- The membership proof is left to Lean; by proof irrelevance any proof gives the same term.
    -- natSub and natDiv (the reading's (a − b)₊ and ⌊a / b⌋) unfolded first, so that omega and simp see − and /.
    Elem a = "( ⟨" ++ a ++ ", by ( try simp only [ IRStatement.natSub , IRStatement.natDiv ] at * ) ; first | assumption | exact ⟨ _ , rfl ⟩ | omega | simp ⟩ )" ;
    FinsetSet a = par ("Finset.toSet" ++ a) ;
    OneArg a = {s = a ; c = a} ;
    MoreArgs a xs = {s = a ++ xs.s ; c = a ++ "," ++ xs.c} ;

    Mem = op "∈" ;
    NotMem = op "∉" ;
    Sub a b = par ("binrel% HasSubset.Subset" ++ a ++ b) ;
    NotSub a b = par ("¬" ++ par ("binrel% HasSubset.Subset" ++ a ++ b)) ;
    Eq = op "=" ;
    Ne = op "≠" ;
    Le = op "≤" ;
    Lt = op "<" ;
    Ge = op "≥" ;
    Gt = op ">" ;
    InEq t a b = op "=" (par (a ++ ":" ++ t)) (par (b ++ ":" ++ t)) ;
    InNe t a b = op "≠" (par (a ++ ":" ++ t)) (par (b ++ ":" ++ t)) ;
    InLe t a b = op "≤" (par (a ++ ":" ++ t)) (par (b ++ ":" ++ t)) ;
    InLt t a b = op "<" (par (a ++ ":" ++ t)) (par (b ++ ":" ++ t)) ;
    InGe t a b = op "≥" (par (a ++ ":" ++ t)) (par (b ++ ":" ++ t)) ;
    InGt t a b = op ">" (par (a ++ ":" ++ t)) (par (b ++ ":" ++ t)) ;
    LengthAtLeast c n = par (n ++ "≤ List.length" ++ c) ;
    HasLength c n = par ("List.length" ++ c ++ "=" ++ n) ;
    IsPrefix p w = par ("List.IsPrefix" ++ p ++ w) ;
    ValuesExactly f a = par ("Set.range" ++ f ++ "=" ++ a) ;
    ValuesIn f a = par ("Set.range" ++ f ++ "⊆" ++ a) ;
    Injective f = par ("Function.Injective" ++ f) ;
    InfiniteType x = par ("Infinite" ++ x) ;
    IsElement x t = par ("IRStatement.Glossary.IsElement" ++ t ++ x) ;
    IsLbl x l = par (l ++ x) ;
    IsNotLbl x l = par ("¬" ++ par (l ++ x)) ;
    LblHolds l xs = par (l ++ xs.s) ;
    LblFails l xs = par ("¬" ++ par (l ++ xs.s)) ;
    LblProp l = l ;
    PredLbl l = {lhs = "(" ++ l ; rhs = ")"} ;
    Preds2 x p q = par (p.lhs ++ x ++ p.rhs ++ "∧" ++ q.lhs ++ x ++ q.rhs) ;
    Preds3 x p q r = par (p.lhs ++ x ++ p.rhs ++ "∧" ++ q.lhs ++ x ++ q.rhs ++ "∧" ++ r.lhs ++ x ++ r.rhs) ;
    Preds4 x p q r t = par (p.lhs ++ x ++ p.rhs ++ "∧" ++ q.lhs ++ x ++ q.rhs ++ "∧" ++ r.lhs ++ x ++ r.rhs
                            ++ "∧" ++ t.lhs ++ x ++ t.rhs) ;
    PredsThen2 x p q s = par (p.lhs ++ x ++ p.rhs ++ "∧" ++ q.lhs ++ x ++ q.rhs ++ "∧" ++ s) ;
    PredsThen3 x p q r s = par (p.lhs ++ x ++ p.rhs ++ "∧" ++ q.lhs ++ x ++ q.rhs ++ "∧" ++ r.lhs ++ x ++ r.rhs
                                ++ "∧" ++ s) ;
    VarHolds f xs = par (f ++ xs.s) ;
    VarFails f xs = par ("¬" ++ par (f ++ xs.s)) ;
    IsCalled g a = par (g ++ a) ;
    IsNotCalled g a = par ("¬" ++ par (g ++ a)) ;
    VarProp v = v ;
    And p q = par (p ++ "∧" ++ q) ;
    AndThree p q r = par (par p ++ "∧" ++ par q ++ "∧" ++ par r) ;
    AndFour p q r t = par (par p ++ "∧" ++ par q ++ "∧" ++ par r ++ "∧" ++ par t) ;
    AndFive p q r t u = par (par p ++ "∧" ++ par q ++ "∧" ++ par r ++ "∧" ++ par t ++ "∧" ++ par u) ;
    Or p q = par (p ++ "∨" ++ q) ;
    Iff p q = par (p ++ "↔" ++ q) ;
    -- ∀ (_ : P), Q rather than P → Q: the same proposition, but Lean elaborates Q with the hypothesis in its
    -- context, so that a hidden proof argument (h := by assumption) can use it.
    Imp p q = par ("∀ ( _ :" ++ p ++ ") ," ++ q) ;
    ImpNamed h p q = par ("∀ (" ++ h ++ ":" ++ p ++ ") ," ++ q) ;
    Not p = par ("¬" ++ par p) ;
    ForallIn x a p = par ("∀" ++ x ++ "∈" ++ a ++ "," ++ p) ;
    ForallAtLeast x lo p = par ("∀ (" ++ x ++ ": ℕ ) ," ++ lo ++ "≤" ++ x ++ "→" ++ p) ;
    ForallOne x t p = par ("∀" ++ x ++ ":" ++ t ++ "," ++ p) ;
    ForallMany ns t p = par ("∀ (" ++ ns.sp ++ ":" ++ t ++ ") ," ++ p) ;
    ExistsSuch x t p = par ("∃" ++ x ++ ":" ++ t ++ "," ++ p) ;
    ExistsMany bs p = par (bs ++ p) ;
    NoneSuch x t p = par ("¬" ++ par ("∃" ++ x ++ ":" ++ t ++ "," ++ p)) ;
    ExistsIn x a p = par ("∃" ++ x ++ "∈" ++ a ++ "," ++ p) ;
    ExistsGe x lo p = par ("∃ (" ++ x ++ ": ℕ ) ," ++ x ++ "≥" ++ lo ++ "∧" ++ p) ;
    ForallBelow x hi p = par ("∀ (" ++ x ++ ": ℕ ) ," ++ x ++ "<" ++ hi ++ "→" ++ p) ;
    ExistsBelow x hi p = par ("∃ (" ++ x ++ ": ℕ ) ," ++ x ++ "<" ++ hi ++ "∧" ++ p) ;
    Frequently x t p = par ("∃ᶠ (" ++ x ++ ":" ++ t ++ ") in Filter.atTop ," ++ p) ;
    Eventually x t p = par ("∀ᶠ (" ++ x ++ ":" ++ t ++ ") in Filter.atTop ," ++ p) ;
    TendstoTop x t b = par ("Filter.Tendsto ( fun (" ++ x ++ ":" ++ t ++ ") =>" ++ b ++ ") Filter.atTop Filter.atTop") ;
    InTendstoTop u x t b = par ("Filter.Tendsto ( fun (" ++ x ++ ":" ++ t ++ ") => (" ++ b ++ ":" ++ u
                                ++ ") ) Filter.atTop Filter.atTop") ;
    TendstoNhdsTop x t b a = par ("Filter.Tendsto ( fun (" ++ x ++ ":" ++ t ++ ") =>" ++ b ++ ") Filter.atTop ( nhds" ++ a ++ ")") ;
    AlmostEvery x t m p = par ("Filter.Eventually ( fun (" ++ x ++ ":" ++ t ++ ") =>" ++ p ++ ") ( MeasureTheory.ae" ++ m ++ ")") ;
    LittleOTop x t a b = par ("Asymptotics.IsLittleO Filter.atTop ( fun (" ++ x ++ ":" ++ t ++ ") =>" ++ a ++ ") ( fun ("
                              ++ x ++ ":" ++ t ++ ") =>" ++ b ++ ")") ;
    ConstFun c = par ("fun _ =>" ++ c) ;
    FunUpdate g a b = par ("Function.update" ++ g ++ a ++ b) ;
    Iterate g k x = par ("Nat.iterate" ++ g ++ k ++ x) ;
    PairFst p = par ("Prod.fst" ++ p) ;
    PairSnd p = par ("Prod.snd" ++ p) ;
    ListRange k = par ("List.range" ++ k) ;
    ListMap x xs b = par ("List.map ( fun" ++ x ++ "=>" ++ b ++ ")" ++ xs) ;

    RePart x = par ("Complex.re" ++ x) ;
    BoolOr a b = par ("Bool.or" ++ a ++ b) ;
    BoolAnd a b = par ("Bool.and" ++ a ++ b) ;
    BoolNot a = par ("Bool.not" ++ a) ;
    Apply f xs = par (f ++ xs.s) ;
    TyT t = t ;
    OneTyArg t = {s = t ; c = t} ;
    MoreTyArgs t xs = {s = t ++ xs.s ; c = t ++ "," ++ xs.c} ;
    SMul = op "•" ;
    Mod = op "%" ;
    Dvd = op "∣" ;
    ModEq n a b = par ("Nat.ModEq" ++ n ++ a ++ b) ;
    Card a = par ("Finset.card" ++ a) ;
    Norm a = par ("Norm.norm" ++ a) ;
    Abs a = par ("abs" ++ a) ;
    Sqrt a = par ("Real.sqrt" ++ a) ;
    Max a b = par ("Max.max" ++ a ++ b) ;
    Min a b = par ("Min.min" ++ a ++ b) ;
    Append = op "++" ;
    Inv a = par ("Inv.inv" ++ a) ;
    Sup x t b = par ("⨆ (" ++ x ++ ":" ++ t ++ ") ," ++ b) ;
    SupIn x a b = par ("⨆" ++ x ++ "∈" ++ a ++ "," ++ b) ;
    SetOfIn x a p = "{" ++ x ++ "∈" ++ a ++ "|" ++ p ++ "}" ;
    Image f a = par ("Set.image" ++ f ++ a) ;
    TopT = "⊤" ;
    AssumeFact p d = "∀ [ Fact" ++ par p ++ "] ," ++ d ;
    FinSum x s b = par ("∑" ++ x ++ "∈" ++ s ++ "," ++ b) ;
    FinProd x s b = par ("∏" ++ x ++ "∈" ++ s ++ "," ++ b) ;
    FinSumAll x t b = par ("∑ (" ++ x ++ ":" ++ t ++ ") ," ++ b) ;
    LowerIntegral x t m b = par ("MeasureTheory.lintegral" ++ m ++ "( fun (" ++ x ++ ":" ++ t ++ ") =>" ++ b ++ ")") ;
    FinSup x s b = par ("Finset.sup" ++ s ++ "( fun" ++ x ++ "=>" ++ b ++ ")") ;
    FinInf x s b = par ("Finset.inf" ++ s ++ "( fun" ++ x ++ "=>" ++ b ++ ")") ;
    FinSupAll x b = par ("Finset.sup Finset.univ ( fun" ++ x ++ "=>" ++ b ++ ")") ;
    FinInfAll x b = par ("Finset.inf Finset.univ ( fun" ++ x ++ "=>" ++ b ++ ")") ;
    FinSupAllWhere x p b = par ("Finset.sup Finset.univ ( fun" ++ x ++ "=> if ir_h :" ++ p ++ "then" ++ b
                                ++ "else ( 0 : Nat ) )") ;
    FinSupAllWhere2 x y p b = par ("Finset.sup Finset.univ ( fun" ++ x ++ "=> Finset.sup Finset.univ ( fun" ++ y
                                   ++ "=> if ir_h :" ++ p ++ "then" ++ b ++ "else ( 0 : Nat ) ) )") ;
    FinSupAllWhere3 x y z p b = par ("Finset.sup Finset.univ ( fun" ++ x ++ "=> Finset.sup Finset.univ ( fun" ++ y
                                     ++ "=> Finset.sup Finset.univ ( fun" ++ z ++ "=> if ir_h :" ++ p ++ "then" ++ b
                                     ++ "else ( 0 : Nat ) ) ) )") ;
    EqTrueWhen t p = par (t ++ "= ( if ir_h :" ++ p ++ "then Bool.true else Bool.false )") ;
    CardWhere x t p = par ("Finset.card ( Finset.filter ( fun (" ++ x ++ ":" ++ t ++ ") =>" ++ p ++ ") Finset.univ )") ;
    CardWherePat a b t p = par ("Finset.card ( Finset.filter ( fun ( (" ++ a.s ++ "," ++ b.tail ++ ") :" ++ t ++ ") =>"
                                ++ p ++ ") Finset.univ )") ;
    LetFinType x d = "∀ (" ++ x ++ ": Type _ ) [ Fintype" ++ x ++ "] ," ++ d ;
    LetFinTypeTwo x y d = "∀ (" ++ x ++ ": Type _ ) (" ++ y ++ ": Type _ ) [ Fintype" ++ x ++ "] [ Fintype" ++ y ++ "] ," ++ d ;
    LetTypeThat x c d = "∀ (" ++ x ++ ": Type _ ) [" ++ c ++ x ++ "] ," ++ d ;
    LetFinTypeThat x c d = "∀ (" ++ x ++ ": Type _ ) [" ++ c ++ x ++ "] [ Fintype" ++ x ++ "] ," ++ d ;
    LetInnerSpace x d = "∀ (" ++ x ++ ": Type _ ) [ NormedAddCommGroup" ++ x ++ "] [ InnerProductSpace ℝ" ++ x ++ "] ," ++ d ;
    LetFinInnerSpace x d = "∀ (" ++ x ++ ": Type _ ) [ NormedAddCommGroup" ++ x ++ "] [ InnerProductSpace ℝ" ++ x
                           ++ "] [ FiniteDimensional ℝ" ++ x ++ "] ," ++ d ;
    LetFinTypeDecEq x d = "∀ (" ++ x ++ ": Type _ ) [ Fintype" ++ x ++ "] [ DecidableEq" ++ x ++ "] ," ++ d ;
    FinProdAll x t b = par ("∏ (" ++ x ++ ":" ++ t ++ ") ," ++ b) ;
    FintypeCard t = par ("Fintype.card" ++ t) ;
    SingletonT a = par ("{" ++ a ++ "}") ;
    BotT = "⊥" ;
    Comp = op "∘" ;
    ComplT a = par ("Compl.compl" ++ a) ;
    TPi x t u = par ("(" ++ x ++ ":" ++ t ++ ") →" ++ u) ;
    TPiClass x t l u = par ("(" ++ x ++ ":" ++ t ++ ") → [" ++ l ++ x ++ "] →" ++ u) ;
    AssumeClassEvery x t a l d = "∀ [ ∀ (" ++ x ++ ":" ++ t ++ ") ," ++ l ++ a ++ "] ," ++ d ;
    AssumeClassEveryOver x t l xs d = "∀ [ ∀ (" ++ x ++ ":" ++ t ++ ") ," ++ l ++ xs.s ++ "] ," ++ d ;
    -- With a hypothesis, so that a proof left to Lean in a branch (⟨X⟩) can use the case: dite of functions that
    -- ignore it is ite, so the kernel accepts this for both.
    IfThenElse p a b = par ("if" ++ "ir_h" ++ ":" ++ p ++ "then" ++ a ++ "else" ++ b) ;
    IfElseCases p a b = par ("if" ++ "ir_h" ++ ":" ++ p ++ "then" ++ a ++ "else" ++ b) ;
    EntryCases xs k b v w = par ("match" ++ "GetElem?.getElem?" ++ xs ++ k ++ "with" ++ "|" ++ "some" ++ b ++ "=>" ++ v ++
      "|" ++ "none" ++ "=>" ++ w) ;
    CaseOf p v = "|" ++ p ++ "=>" ++ v ;
    Match1 t c1 = par ("match" ++ t ++ "with" ++ c1) ;
    Match2 t c1 c2 = par ("match" ++ t ++ "with" ++ c1 ++ c2) ;
    Match3 t c1 c2 c3 = par ("match" ++ t ++ "with" ++ c1 ++ c2 ++ c3) ;
    Match4 t c1 c2 c3 c4 = par ("match" ++ t ++ "with" ++ c1 ++ c2 ++ c3 ++ c4) ;
    Match5 t c1 c2 c3 c4 c5 = par ("match" ++ t ++ "with" ++ c1 ++ c2 ++ c3 ++ c4 ++ c5) ;
    Match6 t c1 c2 c3 c4 c5 c6 = par ("match" ++ t ++ "with" ++ c1 ++ c2 ++ c3 ++ c4 ++ c5 ++ c6) ;
    MatchElse2 t c1 v = par ("match" ++ t ++ "with" ++ c1 ++ "|" ++ "_" ++ "=>" ++ v) ;
    MatchElse3 t c1 c2 v = par ("match" ++ t ++ "with" ++ c1 ++ c2 ++ "|" ++ "_" ++ "=>" ++ v) ;
    MatchElse4 t c1 c2 c3 v = par ("match" ++ t ++ "with" ++ c1 ++ c2 ++ c3 ++ "|" ++ "_" ++ "=>" ++ v) ;
    MatchElse5 t c1 c2 c3 c4 v = par ("match" ++ t ++ "with" ++ c1 ++ c2 ++ c3 ++ c4 ++ "|" ++ "_" ++ "=>" ++ v) ;
    MatchElse6 t c1 c2 c3 c4 c5 v = par ("match" ++ t ++ "with" ++ c1 ++ c2 ++ c3 ++ c4 ++ c5 ++ "|" ++ "_" ++ "=>" ++ v) ;

    -- v0.2.
    TRat = "ℚ" ;
    TNonnegReal = "NNReal" ;
    TPosNat = "PNat" ;
    LetTyBe x t v d = "∀ (" ++ x ++ ":" ++ t ++ ") ," ++ hyp ("@Eq" ++ t ++ x ++ par v) d ;
    OneCond p = {ex = "∃ ( _ :" ++ p ++ ") ," ; all = "∀ ( _ :" ++ p ++ ") ,"} ;
    MoreConds p cs = {ex = "∃ ( _ :" ++ p ++ ") ," ++ cs.ex ; all = "∀ ( _ :" ++ p ++ ") ," ++ cs.all} ;
    ExistsWith x t cs p = par ("∃" ++ x ++ ":" ++ t ++ "," ++ cs.ex ++ p) ;
    ExistsManyWith bs cs p = par (bs ++ cs.ex ++ p) ;
    Floor x = par ("Int.floor" ++ x) ;
    Ceil x = par ("Int.ceil" ++ x) ;
    Factorial n = par ("Nat.factorial" ++ n) ;
    Choose n k = par ("Nat.choose" ++ n ++ k) ;
    Logb b x = par ("Real.logb" ++ b ++ x) ;
    ImPart x = par ("Complex.im" ++ x) ;
    IntervalCC a b = par ("Set.Icc" ++ a ++ b) ;
    IntervalCO a b = par ("Set.Ico" ++ a ++ b) ;
    IntervalOC a b = par ("Set.Ioc" ++ a ++ b) ;
    IntervalOO a b = par ("Set.Ioo" ++ a ++ b) ;
    SetLit a xs = "{" ++ a ++ "," ++ xs.c ++ "}" ;
    Preimage f a = par ("Set.preimage" ++ f ++ a) ;
    PolyEval x p = par ("Polynomial.eval" ++ x ++ p) ;
    PolyCoeff p k = par ("Polynomial.coeff" ++ p ++ k) ;
    PolyDeriv p = par ("Polynomial.derivative" ++ p) ;

    -- Guarded quantifiers, shared comparisons and chains.
    ForallWith x t cs p = par ("∀" ++ x ++ ":" ++ t ++ "," ++ cs.all ++ p) ;
    CmpLt b = {op = "<" ; b = b} ;
    CmpLe b = {op = "≤" ; b = b} ;
    CmpGt b = {op = ">" ; b = b} ;
    CmpGe b = {op = "≥" ; b = b} ;
    CmpNe b = {op = "≠" ; b = b} ;
    CmpMem b = {op = "∈" ; b = b} ;
    -- x > 0 ∧ y > 0 ∧ z > 0, which ∧ groups to the right; EachAnd continues it: x > 0 ∧ y > 0 ∧ P.
    EachTwo x y c = {s = op c.op x c.b ++ "∧" ++ op c.op y c.b ; c = c} ;
    EachMore x e = {s = op e.c.op x e.c.b ++ "∧" ++ e.s ; c = e.c} ;
    AllEach e = par e.s ;
    EachAnd e p = par (e.s ++ "∧" ++ p) ;
    Chain a c d = par (op c.op a c.b ++ "∧" ++ op d.op c.b d.b) ;
    ChainAnd a c d p = par (op c.op a c.b ++ "∧" ++ op d.op c.b d.b ++ "∧" ++ p) ;
    FinsetRangeUpTo m = par ("Finset.range" ++ par (m ++ "+ 1")) ;
    ListRangeUpTo m = par ("List.range" ++ par (m ++ "+ 1")) ;
    FinSumIcc x t a b f = par ("∑" ++ x ++ "∈" ++ "Finset.Icc" ++ par (a ++ ":" ++ t) ++ b ++ "," ++ f) ;
    FinProdIcc x t a b f = par ("∏" ++ x ++ "∈" ++ "Finset.Icc" ++ par (a ++ ":" ++ t) ++ b ++ "," ++ f) ;

}
