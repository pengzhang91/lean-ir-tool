-- Abstract syntax of the IR statement reader. Every construction has an English
-- rendering (IREng) and a Lean interpretation (IRLean) with the same slots.
-- A reading's lexicon adds only names: variables (Var), numerals (Numeral) and labels of
-- Lean constants (Lbl). A label is made from the constant's Lean
-- name by one fixed algorithm, so it needs no review of its own.
-- A project's extensions (ir.toml, [grammar] extensions) add constructions for the vocabulary of its domain:
-- abstract modules that extend IR, each with an English and a Lean concrete module.
abstract IR = {
  flags startcat = Doc ;
  cat Doc ; Outline ; Concl ; Items ; Prop ; Term ; Args ; Ty ; TyArgs ;
      Var ; Lbl ; Numeral ; Ref ; Names ; Binds ; ClassAdj ; Case ; Pred ; TyUs ; Pat ; Doms ; Val ; Made ;
  fun
    Reading : Outline -> Doc ;

    -- Introductions, assumptions and choices.
    LetTy : Var -> Ty -> Outline -> Outline ;
    LetMany : Names -> Ty -> Outline -> Outline ;
    -- Types in universes of their own, in one sentence: "Let F, Input and Register be types in universes u_1, u_2 and
    -- u_3, respectively" (the type and its universe, in order).
    LetTypesIn : TyUs -> Outline -> Outline ;
    TwoTyU : Var -> Var -> Var -> Var -> TyUs ;   -- two at least: one type is LetTy
    MoreTyU : Var -> Var -> TyUs -> TyUs ;
    LetTyWith : Var -> Ty -> Prop -> Outline -> Outline ;
    LetIn : Var -> Term -> Outline -> Outline ;
    LetInWith : Var -> Term -> Prop -> Outline -> Outline ;
    LetGe : Var -> Term -> Outline -> Outline ;
    LetGeWith : Var -> Term -> Prop -> Outline -> Outline ;
    AssumeDecEq : Term -> Outline -> Outline ;
    AssumeInfinite : Var -> Outline -> Outline ;
    AssumeClass : Term -> Lbl -> Outline -> Outline ;
    AssumeClassTwo : Var -> Var -> Lbl -> Outline -> Outline ;
    AssumeClassThree : Var -> Var -> Var -> Lbl -> Outline -> Outline ;
    -- The same with a class named by a noun, in the plural: "Assume that G and H are *groups*."
    AssumeClassTwoNoun : Var -> Var -> Lbl -> Outline -> Outline ;
    AssumeClassThreeNoun : Var -> Var -> Var -> Lbl -> Outline -> Outline ;
    AssumeIsTwo : Var -> ClassAdj -> ClassAdj -> Outline -> Outline ;
    AssumeIsThree : Var -> ClassAdj -> ClassAdj -> ClassAdj -> Outline -> Outline ;
    ClassLbl : Lbl -> ClassAdj ;
    ClassNoun : Lbl -> ClassAdj ;   -- a class named by a noun: "a *field*"
    AssumeClassNoun : Term -> Lbl -> Outline -> Outline ;   -- "Assume that F is a *comm ring*."
    ClassInfinite : ClassAdj ;
    AssumeClassOver : Lbl -> TyArgs -> Outline -> Outline ;
    Define : Var -> Term -> Outline -> Outline ;
    -- "Let M = v, an element of T.": a local definition with its type (a structure's entry).
    DefineTy : Var -> Ty -> Term -> Outline -> Outline ;
    Suppose : Prop -> Outline -> Outline ;
    SupposeNamed : Var -> Prop -> Outline -> Outline ;
    ThereIs : Var -> Ty -> Names -> Outline -> Outline ;
    ThereIsFree : Var -> Ty -> Outline -> Outline ;
    ThereAre : Binds -> Names -> Outline -> Outline ;
    ThereAreFree : Binds -> Outline -> Outline ;
    OneBind : Var -> Ty -> Binds ;
    MoreBinds : Var -> Ty -> Binds -> Binds ;
    -- Two or more objects of one type, the first and the rest: "q, w, h ∈ ℕ", "words x and y".
    ManyBind : Var -> Names -> Ty -> Binds ;
    ManyBinds : Var -> Names -> Ty -> Binds -> Binds ;

    -- Conclusions.
    FactNamed : Var -> Prop -> Outline -> Outline ;
    Then : Concl -> Outline ;
    Claim : Prop -> Outline ;
    Finally : Prop -> Concl ;
    -- Three to five claims in one sentence, "P, Q and R" (each bracketed unless it is simple): P ∧ Q ∧ R.
    AndThree : Prop -> Prop -> Prop -> Prop ;
    AndFour : Prop -> Prop -> Prop -> Prop -> Prop ;
    AndFive : Prop -> Prop -> Prop -> Prop -> Prop -> Prop ;
    Also : Prop -> Concl -> Concl ;
    AllHold : Items -> Outline ;
    Equivalent, EitherOr : Outline -> Outline -> Outline ;

    -- Definition statements of the glossary.
    ByDefinitionThen : Prop -> Outline -> Outline ;
    -- A definition's own claim, opened by "By definition," (the glossary): after its parameters, or on its own.
    ByDefinitionConcl : Concl -> Outline ;
    Obtain : Ty -> Outline ;
    -- A structure's entry: its constructor with the fields' labels (Glossary.lean), read “Together, these make the T
    -- whose *f* is x and whose *g* is y.” Made is only what a constructor-by-fields rule (sf_, generated per reading)
    -- makes, so that the entry ties every value to its field's label.
    Make : Made -> Ty -> Outline ;
    MadeTerm : Made -> Term ;   -- the same constructor application elsewhere in a term: “the *T* whose *f* is x …”
    DefinedType : Ty -> Ty -> Outline ;
    DefinedTypeArgs : Lbl -> Args -> Ty -> Outline ;   -- "Elements of *stream*(n, k) are …": no longer selected (DefinedType says "By definition, elements of …"); kept for the projects' signatures
    ExactlyOne : Prop -> Prop -> Outline ;
    OneItem : Outline -> Items ;
    MoreItems : Outline -> Items -> Items ;

    -- Types of bound variables.
    TNat, TReal, TInt, TComplex, TBool, TProp, TType, TType0, TSort : Ty ;
    TTypeU : Var -> Ty ;
    TProof : Prop -> Ty ;
    TSeq, TFinset, TSet, TList, TOption : Ty -> Ty ;
    TVar : Var -> Ty ;
    TVarApp : Var -> Args -> Ty ;
    TLblArgs : Lbl -> Args -> Ty ;
    -- A type of the project applied to one type, or two, whose label names what its elements are (Tables/Over.tsv):
    -- "a *language family* over α", "a *learner* over I and over N".
    TLblOver : Lbl -> Ty -> Ty ;
    TLblOver2 : Lbl -> Ty -> Ty -> Ty ;
    TMember : Term -> Ty ;
    TFin : Term -> Ty ;
    -- EuclideanSpace ℝ (Fin k): "ℝ<sup>k</sup>"; ENNReal: "[0, ∞]".
    TEuclid : Term -> Ty ;
    TZeroToInfinity : Ty ;
    TFinUpTo : Term -> Ty ;
    TEquiv, TFun, TProd, TSum, TEmbed : Ty -> Ty -> Ty ;
    TLbl : Lbl -> Ty ;
    -- A curried function type, A → B → C → D: "a function from A, B and C to D".
    TwoDoms : Ty -> Ty -> Doms ;
    MoreDoms : Ty -> Doms -> Doms ;
    TFunMany : Doms -> Ty -> Ty ;
    OneTy : Ty -> TyArgs ;
    MoreTy : Ty -> TyArgs -> TyArgs ;

    -- Lists of names.
    RVar : Var -> Ref ;
    OneName : Ref -> Names ;
    MoreNames : Ref -> Names -> Names ;

    -- Terms.
    V : Var -> Term ;
    NumT : Numeral -> Term ;
    LblT : Lbl -> Term ;
    LblApp : Lbl -> Args -> Term ;
    LblOf : Lbl -> Term -> Term ;
    FinsetRange : Term -> Term ;
    Call : Var -> Args -> Term ;
    Diff, Union, Inter, Add, Minus, Mul, Div, Pow : Term -> Term -> Term ;
    Neg, Cast : Term -> Term ;
    -- Division and subtraction of natural numbers, which differ from exact arithmetic: ⌊a / b⌋ and (a − b)₊.
    NatDiv, NatSub : Term -> Term -> Term ;
    -- Lean library functions in words: f with a sent to b (Function.update), f applied n times to x (Nat.iterate),
    -- the first and second components of a pair, the list [0, 1, …, n − 1] (List.range), and the list of b for the
    -- entries x of xs (List.map).
    FunUpdate, Iterate : Term -> Term -> Term -> Term ;
    PairFst, PairSnd, ListRange : Term -> Term ;
    ListMap : Var -> Term -> Term -> Term ;
    -- (X : T): a term with its type, where Lean cannot infer it: a numeral, a pair, or a type conversion to T.
    As : Term -> Ty -> Term ;
    Lam : Var -> Term -> Term ;
    -- A function of a pair by its components: "((a, b), c) ↦ X".
    PVar : Var -> Pat ;
    PPair : Pat -> Pat -> Pat ;
    LamPair : Pat -> Pat -> Term -> Term ;   -- a pair at the top: "(a, b) ↦ X" is not "a ↦ X"
    -- A field's value in a constructor-by-fields rule (sf_, generated per reading): a category without parameters,
    -- so that a rule with k fields compiles to one rule, not one per bracket class of each value (10^k).
    FieldVal : Term -> Val ;
    LamTy : Var -> Ty -> Term -> Term ;
    LamP : Var -> Prop -> Term ;
    LamPTy : Var -> Ty -> Prop -> Term ;
    SetOfTy : Var -> Ty -> Prop -> Term ;
    SetOfOutside : Var -> Ty -> Term -> Prop -> Term ;
    FilterSet : Var -> Term -> Prop -> Term ;
    Pair : Term -> Term -> Term ;
    UnitT, ListNil, Univ : Term ;
    ListOf : Args -> Term ;
    Elem : Term -> Term ;
    FinsetSet : Term -> Term ;
    OneArg : Term -> Args ;
    MoreArgs : Term -> Args -> Args ;

    -- Propositions.
    Mem, NotMem, Sub, NotSub, LengthAtLeast, HasLength, IsPrefix : Term -> Term -> Prop ;
    Eq, Ne, Le, Lt, Ge, Gt : Term -> Term -> Prop ;
    ValuesExactly, ValuesIn : Var -> Term -> Prop ;
    Injective : Var -> Prop ;
    InfiniteType : Term -> Prop ;
    IsElement : Term -> Ty -> Prop ;   -- the glossary's statement of a constructor (Glossary.lean)
    IsLbl, IsNotLbl : Term -> Lbl -> Prop ;
    LblHolds, LblFails : Lbl -> Args -> Prop ;
    LblProp : Lbl -> Prop ;
    -- One subject with two to four predicates, for a conjunction P ∧ (Q ∧ …) whose conjuncts all say something of
    -- it: "M is *deterministic*, *log space* and *decides* A". A predicate is a label ("is *log space*") or a
    -- frame of Frames.tsv that starts with its subject ("*decides* A …", made with the page's labels).
    PredLbl : Lbl -> Pred ;
    Preds2 : Term -> Pred -> Pred -> Prop ;
    Preds3 : Term -> Pred -> Pred -> Pred -> Prop ;
    Preds4 : Term -> Pred -> Pred -> Pred -> Pred -> Prop ;
    -- The same, with a last statement of its own, whose closing words ("… regardless of its coin tape") must not
    -- reach the predicates before it: "M is *deterministic* and *log space*, and M *decides* A …" is P ∧ (Q ∧ R).
    PredsThen2 : Term -> Pred -> Pred -> Prop -> Prop ;
    PredsThen3 : Term -> Pred -> Pred -> Pred -> Prop -> Prop ;
    VarHolds, VarFails : Var -> Args -> Prop ;
    VarProp : Var -> Prop ;
    And, Or, Iff, Imp : Prop -> Prop -> Prop ;
    ImpNamed : Var -> Prop -> Prop -> Prop ;
    Not : Prop -> Prop ;
    ForallIn : Var -> Term -> Prop -> Prop ;
    ForallAtLeast : Var -> Term -> Prop -> Prop ;
    ForallOne : Var -> Ty -> Prop -> Prop ;
    ForallMany : Names -> Ty -> Prop -> Prop ;
    ExistsSuch, NoneSuch : Var -> Ty -> Prop -> Prop ;
    -- Several objects chosen at once inside a proposition: "there are q, w, h ∈ ℕ and an element M of … such that P".
    ExistsMany : Binds -> Prop -> Prop ;
    ExistsIn, ExistsGe : Var -> Term -> Prop -> Prop ;
    ForallBelow, ExistsBelow : Var -> Term -> Prop -> Prop ;
    Frequently, Eventually : Var -> Ty -> Prop -> Prop ;
    -- Filter.Tendsto (fun x => b) atTop atTop: "b → ∞ as x → ∞ in T".
    TendstoTop : Var -> Ty -> Term -> Prop ;
    -- Filter.Eventually (fun x => P) (MeasureTheory.ae μ): "for almost every x ∈ T under μ, P".
    AlmostEvery : Var -> Ty -> Term -> Prop -> Prop ;
    -- Asymptotics.IsLittleO atTop (fun x => a) (fun x => b): "a = o(b) as x → ∞ in T".
    LittleOTop : Var -> Ty -> Term -> Term -> Prop ;
    -- A function that ignores its argument, fun _ => c: "the constant function c" (Lean infers the domain).
    ConstFun : Term -> Term ;

    -- General notation.
    RePart : Term -> Term ;
    -- Booleans: a ∨ b, a ∧ b and ¬a are Bool.or, Bool.and and Bool.not (Lean's ||, && and !).
    BoolOr, BoolAnd : Term -> Term -> Term ;
    BoolNot : Term -> Term ;
    Apply : Term -> Args -> Term ;
    TyT : Ty -> Term ;
    OneTyArg : Ty -> Args ;
    MoreTyArgs : Ty -> Args -> Args ;
    SMul, Mod : Term -> Term -> Term ;
    Dvd : Term -> Term -> Prop ;
    ModEq : Term -> Term -> Term -> Prop ;
    Card, Norm, Abs, Inv : Term -> Term ;
    Sqrt : Term -> Term ;   -- Real.sqrt
    Max, Min : Term -> Term -> Term ;
    Append : Term -> Term -> Term ;   -- a ++ b, as of two lists
    Sup : Var -> Ty -> Term -> Term ;
    SupIn : Var -> Term -> Term -> Term ;
    SetOfIn : Var -> Term -> Prop -> Term ;
    Image : Term -> Term -> Term ;
    TopT : Term ;
    AssumeFact : Prop -> Outline -> Outline ;
    FinSum, FinProd : Var -> Term -> Term -> Term ;
    -- MeasureTheory.lintegral μ (fun x => b): "∫⁻ x ∈ T, b ∂μ".
    LowerIntegral : Var -> Ty -> Term -> Term -> Term ;
    FinSumAll, FinProdAll : Var -> Ty -> Term -> Term ;
    -- The supremum and the infimum of a finite family (Finset.sup, Finset.inf), over the elements of a finite set or of
    -- a whole type; of no values they are the least or the greatest element (0 for ℕ).
    FinSup, FinInf : Var -> Term -> Term -> Term ;
    FinSupAll, FinInfAll : Var -> Term -> Term ;
    -- The number of elements of a finite type with a property: #(Finset.filter p univ).
    CardWhere : Var -> Ty -> Prop -> Term ;
    -- A type with a Fintype instance, one or two at a time: (I : Type _) [Fintype I], (I J : Type _) [Fintype I] [Fintype J].
    LetFinType : Var -> Outline -> Outline ;
    LetFinTypeTwo : Var -> Var -> Outline -> Outline ;
    -- A type with an instance of a class right after it: "Let F be a type that is a *field*", "Let Γ be a finite type
    -- that is *inhabited*" ([C Γ] [Fintype Γ]), and "Let K be a finite type with decidable equality".
    LetTypeThat : Var -> ClassAdj -> Outline -> Outline ;
    LetFinTypeThat : Var -> ClassAdj -> Outline -> Outline ;
    LetInnerSpace : Var -> Outline -> Outline ;      -- a real inner product space: three instances in one
    LetFinInnerSpace : Var -> Outline -> Outline ;   -- … and finite-dimensional
    LetFinTypeDecEq : Var -> Outline -> Outline ;
    FintypeCard : Ty -> Term ;
    SingletonT : Term -> Term ;
    BotT : Term ;
    Comp : Term -> Term -> Term ;
    ComplT : Term -> Term ;
    TPi : Var -> Ty -> Ty -> Ty ;
    TPiClass : Var -> Ty -> Lbl -> Ty -> Ty ;
    AssumeClassEvery : Var -> Ty -> Term -> Lbl -> Outline -> Outline ;
    AssumeClassEveryOver : Var -> Ty -> Lbl -> Args -> Outline -> Outline ;
    IfThenElse : Prop -> Term -> Term -> Term ;
    -- The same when b is itself a case split: "(a if P, and otherwise (…))".
    IfElseCases : Prop -> Term -> Term -> Term ;
    -- EntryCases xs k b v w is `match xs[k]? with | some b => v | none => w`: v when xs has an entry b at position k
    -- (b is new), and w when it has none.
    EntryCases : Term -> Term -> Var -> Term -> Term -> Term ;
    -- A match on one value t: Matchk t (CaseOf p₁ v₁) … (CaseOf pₖ vₖ) is vᵢ for the case whose pattern pᵢ t has (the
    -- variables of a pattern are new). The selector uses it only for patterns that no value matches twice. A case is
    -- its own category so that a rule has one Term argument for t, not 2k + 1 (GF expands each Term's precedence).
    CaseOf : Term -> Term -> Case ;
    Match1 : Term -> Case -> Term ;
    Match2 : Term -> Case -> Case -> Term ;
    Match3 : Term -> Case -> Case -> Case -> Term ;
    Match4 : Term -> Case -> Case -> Case -> Case -> Term ;
    Match5 : Term -> Case -> Case -> Case -> Case -> Case -> Term ;
    Match6 : Term -> Case -> Case -> Case -> Case -> Case -> Case -> Term ;
    -- MatchElsek t c₁ … cₖ₋₁ v: the same with a last case `| _ => v` for every other value of t.
    MatchElse2 : Term -> Case -> Term -> Term ;
    MatchElse3 : Term -> Case -> Case -> Term -> Term ;
    MatchElse4 : Term -> Case -> Case -> Case -> Term -> Term ;
    MatchElse5 : Term -> Case -> Case -> Case -> Case -> Term -> Term ;
    MatchElse6 : Term -> Case -> Case -> Case -> Case -> Case -> Term -> Term ;
    UsingInst : Term -> Term -> Term ;   -- a term that needs an instance instance resolution does not find
    UsingInstP : Prop -> Term -> Prop ;

}
