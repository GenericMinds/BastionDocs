- source_spec: `spec-m1-server-template-cleanup.md`
  summary: Consider decoupling ordinary Survivor creation from stock profession parsing.
  evidence: CharacterCreation still normalizes incoming Profession through ProfessionInfo before the Survivor branch; this predates cleanup. Legacy saved-character validation and pre-SA staff fallback still require the loader. Changing event-argument semantics or loader timing needs a separate bounded change.
