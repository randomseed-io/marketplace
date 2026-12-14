# Selektor — pseudokod, przykłady i kontrakt wykonawczy

Czytaj, gdy: przypadek jest trudny i potrzebny jest wzorzec pełnej odpowiedzi; selektor ma
zostać zaimplementowany w kodzie; albo trzeba pokazać użytkownikowi, jak przebiega dobór.

## Pseudokod selektora

```text
function choose_strategies(problem):
    validate(problem)
    diagnosis = diagnose(problem)
    structural = diagnose_optional_structural_signals(problem, [
        causal_shape, emergence, claim_strength, evidence_goal, layer_state, reification,
        trace_availability,
        evidence_topology, viewpoint_coverage
    ])
    structural.triangulation_required = derive_triangulation_required(
        problem, structural
    )
    missing_evidence = diagnose_missing_evidence(problem, structural)
    safety = derive_hard_safety_requirements(problem)

    scores = map(strategy_id -> 0)
    reasons = map(strategy_id -> [])
    meta_scores = map(metaheuristic_id -> 0)

    apply_hard_safety_gates(problem, safety)
    eligible_synthetics = synthetics_whose_trigger_passes(problem, structural)
    disqualify_other_synthetics(scores, eligible_synthetics)
    if structural.triangulation_required:
        require_triangulation_evidence_gate(problem)
    if structural.reification in [suspected, strong]:
        inspect_trace_availability(problem, [record, retrieve, check])

    for strategy in PHASE_BASE[problem.phase]:
        scores[strategy] += 2
        reasons[strategy].append("phase")

    for rule in PROBLEM_CLASS_RULES:
        if rule.matches(problem):
            for strategy in rule.primary:
                scores[strategy] += 3
                reasons[strategy].append(rule.id)
            scores[rule.counterweight] += 1
            meta_scores[rule.meta] += 2

    apply_point_modifiers(problem, scores, reasons)
    disqualify_unsafe_real_world_actions(problem, scores)

    ranked = sort_desc(scores)

    primary = []
    for candidate in ranked:
        if adds_functional_diversity(candidate, primary)
           and synthetic_budget_is_justified(candidate, primary, structural)
           and len(primary) < 4:
            primary.append(candidate)

    while len(primary) < 2:
        candidate = best_safe_eligible_diverse_candidate_not_in(primary)
        if candidate is none:
            return insufficient_safe_strategy_set(
                diagnosis, primary, missing_evidence, safety
            )
        primary.append(candidate)

    if only_representation_strategies(primary):
        primary = replace_lowest_representation(primary, best_available([
            test, check, exemplify, leap_in_in_safe_scope
        ]))

    counterweight = complement_or_shadow_control_of(primary[0])
    if not shadow_relevant(primary[0], problem):
        counterweight = best_shadow_control(primary, problem)

    meta = choose_metaheuristic(problem, primary, meta_scores)

    sequence = order_by_phase_transition(primary)
    helper_protocols = derive_helper_protocols(problem, sequence)
    stop_conditions = derive_stop_conditions(problem, sequence)
    safety = extend_safety_requirements(problem, sequence, safety)
    confidence = estimate_confidence(
        problem, diagnosis, sequence, missing_evidence
    )

    return {
        diagnosis,
        primary_strategies: primary,
        counterweight,
        metaheuristic: meta,
        ordered_sequence: sequence,
        helper_protocols,
        missing_evidence,
        evidence_topology: structural.evidence_topology,
        stop_conditions,
        safety_conditions: safety,
        reasons,
        confidence
    }
```

## Reguły kolejności

Gdy kilka strategii uzyskuje podobny wynik, domyślna kolejność powinna przechodzić od kontaktu i ramy do działania oraz kontroli:

```text
frame
  -> expose material
  -> expand or reduce the option space
  -> expose or build abstraction layers
  -> build one or more situated models
  -> choose
  -> act
  -> check or triangulate
  -> learn
```

W identyfikatorach katalogu:

```text
[define | question | display]
  -> [search | retrieve | record]
  -> [build-up | eliminate | classify | reduce]
  -> [stratify | de-reify]
  -> [relate | constellate | co-constitute | re-root | compare | hypothesize | diagram]
  -> [select | plan | work-backwards]
  -> [commit | work-forwards | manipulate | adapt]
  -> [test | check | triangulate | record]
  -> [recall | generalize | vary | change]
```

Nie każdy problem wymaga pełnego przebiegu. Agent może wejść w dowolnym miejscu, lecz powinien umieć wskazać, które wcześniejsze funkcje są już spełnione i na jakiej podstawie.

## Trzy przykłady działania selektora

### Przykład A — sprzeczne zapisy w sprawie o wysokiej stawce

**Wejście**

```yaml
phase: evaluation
clarity: medium
novelty: medium
stakes: high
reversibility: limited
time_pressure: medium
evidence: contradictory
emergence: none
evidence_topology: partly_independent
solution_space: broad
fixation: suspected
structure: stable
recurrence: one_off
human_load: high
coordination: institution
ethical_risk: medium
dominant_strategy: recall
failure_signal: "strony przedstawiają zgodne wewnętrznie, ale wzajemnie sprzeczne osie czasu"
```

**Wynik**

- **Zestaw:** `record → display → hypothesize → triangulate`.
- **Przeciwwaga:** `question`, szczególnie wobec definicji "ta sama transakcja" i statusu poszczególnych źródeł.
- **Metaheurystyka:** `change`, jeżeli jedna oś czasu wymaga coraz większej liczby wyjątków.
- **Warunek zatrzymania:** każde kluczowe twierdzenie ma źródło i lineage; wspólne źródła zostały zapadnięte do jednej rodziny; sprzeczności rozstrzygnięto albo jawnie oznaczono; dalszy materiał nie zmienia żądanej decyzji.
- **Bramka bezpieczeństwa:** nie wolno zastąpić dokumentów samym przypomnieniem uczestników ani domknąć narracji przed sprawdzeniem identyfikatorów, dat i przepływu odpowiedzialności.

### Przykład B — twórcze utknięcie przy niskiej stawce

**Wejście**

```yaml
phase: exploration
clarity: medium
novelty: high
stakes: low
reversibility: easy
time_pressure: low
evidence: adequate
solution_space: narrow
fixation: strong
structure: unknown
recurrence: one_off
human_load: low
coordination: solo
ethical_risk: low
dominant_strategy: focus
failure_signal: "kolejne wersje różnią się detalami, ale zachowują ten sam układ"
```

**Wynik**

- **Zestaw:** `release → translate → play → randomize`.
- **Przeciwwaga:** `select`, uruchomiona dopiero po powstaniu kilku jakościowo różnych wariantów.
- **Metaheurystyka:** `cycle` pomiędzy eksploracją i krótką oceną.
- **Warunek zatrzymania:** powstały co najmniej trzy różne struktury, z których jedna budzi energię wystarczającą do rozwinięcia.
- **Bramka bezpieczeństwa:** brak szczególnych ograniczeń; losowość służy generowaniu materiału, nie końcowemu wyborowi.

### Przykład C — emergentna degradacja układu potwierdzana z jednego streamu

**Wejście**

```yaml
phase: evaluation
clarity: medium
novelty: high
stakes: high
reversibility: limited
time_pressure: medium
evidence: noisy
causal_shape: constellational
emergence: claimed
claim_strength: strong
layer_state: conflated
reification: suspected
trace_availability: partial
evidence_topology: common_root
viewpoint_coverage: partial
solution_space: narrow
fixation: suspected
structure: changing
recurrence: recurring
human_load: medium
coordination: institution
ethical_risk: medium
dominant_strategy: chart
failure_signal: "lokalne czasy zadań maleją, lecz throughput i doświadczenie użytkowników pogarszają się; trzy dashboardy czytają ten sam event stream"
```

**Wynik**

- **Zestaw:** `stratify → constellate → triangulate`.
- **Powód trzech syntetyków:** każdy przechodzi inną bramkę i pełni odrębną funkcję:
  `stratify` ustanawia kontrakty warstw, `constellate` rozróżnia układy warunków, a
  `triangulate` potwierdza mocny claim.
- **Protokoły:** `leave-a-drill-path` dla przejść telemetry → metric → claim oraz
  `emergence-evidence-gate`; korelacja zdarzeń jest jednym trybem triangulacji.
- **Ślad:** `trace_availability: partial`; wykonaj `retrieve → check`, oznacz
  rekonstrukcję najwyżej jako częściową, a brakujący materiał pozostaw w
  `missing_evidence`.
- **Przeciwwaga:** `separate` — fault injection ma rozróżnić wpływ pojedynczych warunków
  od ich konfiguracji.
- **Metaheurystyka:** `repeat` na niezależnych oknach i przy odmiennych trybach obciążenia.
- **Warunek zatrzymania:** każda warstwa ma jawny kontrakt i straty; istnieją
  perturbacje rozróżniające konstelacje; mocny claim wspierają co najmniej dwa częściowo
  niezależne lineages albo pozostaje on nierozstrzygnięty.
- **Bramka bezpieczeństwa:** dashboardy wspólnego streamu są jedną rodziną dowodową;
  nie wolno promować lokalnej korelacji do przyczyny ani publicznego faktu bez mostu
  warstwowego.

## Minimalna polityka wykonawcza dla agenta

Poniższy blok może zostać potraktowany jako skrócony kontrakt sterujący:

```yaml
thinking_strategy_selector:
  derived_signals:
    triangulation_required: "evidence_goal == corroborate or (claim_strength == strong and (emergence in [suspected, claimed] or causal_shape in [constellational, reciprocal] or layer_state == conflated)) or (stakes == high and evidence in [noisy, contradictory])"

  selection:
    primary_count: [2, 4]
    synthetic_default_max: 1
    synthetic_over_default_requires_distinct_functions: true
    safety_requirements_outside_primary_count: true
    counterweight_count: 1
    metaheuristic_count: 1
    require_stop_condition: true
    require_reason_for_each_strategy: true
    fail_closed_if_safe_primary_count_unmet: true

  synthetic_gates:
    deny_without_trigger: true
    rules:
      constellate: "causal_shape in [constellational, reciprocal] and single_factor_models_fail == true"
      co-constitute: "identity_or_contract_changes_when_relation_is_removed == true"
      re-root: "viewpoint_coverage in [single, partial] and decision_relevant_local_difference in [cost, dependency, access, power, authority]"
      stratify: "layer_state == conflated or recursive_abstraction_chain == true"
      de-reify: "reification in [suspected, strong]"
      triangulate: "triangulation_required == true and evidence_topology != triangulated"

  hard_rules:
    - when: "stakes == high and reversibility == hard"
      require_before_real_action: [work-backwards, plan, simulate, check]
      forbid_as_real_action: [guess, leap-in, play, randomize, force]

    - when: "ethical_risk == high"
      boost: [question, relate, check, hold-back]
      require_controls:
        - decision_owner
        - cost_bearers
        - appeal_or_exit_path
        - data_minimization
        - consent_when_applicable
      require_human_review: true

    - when: "fixation == strong"
      boost: [change, randomize, release, translate, question]
      penalize: [repeat, focus, systemize, assume]

    - when: "solution_space in [empty, narrow]"
      boost: [build-up, search, associate, imagine, play]

    - when: "solution_space in [broad, overloaded]"
      boost: [eliminate, classify, reduce, select]

    - when: "evidence == contradictory"
      boost: [display, compare, hypothesize, check]
      delay: [commit]

    - when: "triangulation_required == true and evidence_topology != triangulated"
      require: [triangulate]
      require_multiple_source_lineages: true
      reject_single_trace_as_confirmation: true
      preserve_claim_strength_until_threshold_passes: true

    - when: "triangulation_required == true and evidence_topology == triangulated"
      require_triangulation_evidence_gate_passed: true
      audit_source_lineages_and_failure_modes: true
      preserve_claim_strength_until_threshold_passes: true

    - when: "emergence in [suspected, claimed] and triangulation_required == true"
      record_unknown_causal_remainder: true

    - when: "layer_state == conflated"
      boost: [stratify, de-reify, separate, define]
      require_layer_contracts: true

    - when: "reification in [suspected, strong]"
      boost: [de-reify, retrieve, hypothesize, test]
      require_trace_availability_check: true
      preserve_conventional_contract_and_owner: true

    - when: "evidence_topology in [single, common_root] and triangulation_required == true"
      boost: [triangulate, search, record]
      delay: [commit, generalize, predict]

    - when: "recurrence == recurring and structure == stable"
      boost: [systemize, record, check, repeat]
      require_exception_path: true

  invariants:
    - "strategy is a temporary move, not an identity"
    - "model output must not be represented as the territory itself"
    - "higher abstraction layers are contracts, not ranks of reality or authority"
    - "an abstract may function as a concrete for the next layer only with explicit provenance, loss and scope"
    - "multiple displays of one lineage count as one evidence family"
    - "correlation can support a pattern but does not by itself establish causation"
    - "de-reification reconstructs candidate mechanisms, never a guaranteed canonical inverse"
    - "memorize and recall are not authoritative substitutes for record, retrieve and check"
    - "people affected by a decision retain agency, review and appeal where feasible"
    - "every high-impact action has an owner, evidence basis and rollback or explicit acceptance of irreversibility"
    - "when effort rises and information gain falls, reconsider the strategy class"

  output_required:
    - diagnosis
    - primary_strategies
    - counterweight
    - metaheuristic
    - ordered_sequence
    - helper_protocols
    - missing_evidence
    - evidence_topology
    - stop_conditions
    - safety_conditions
    - confidence
```

Najważniejszą własnością tego systemu nie jest poprawne nazwanie heurystyk. Jest nią zdolność do rozpoznania, że bieżący sposób patrzenia współtworzy problem — i że agent, podobnie jak człowiek, powinien umieć zmienić nie tylko odpowiedź, lecz także ruch, który odpowiedź wytwarza.
