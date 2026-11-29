- source_spec: `spec-m1-server-template-cleanup.md`
  summary: Consider decoupling ordinary Survivor creation from stock profession parsing.
  evidence: CharacterCreation still normalizes incoming Profession through ProfessionInfo before the Survivor branch; this predates cleanup. Legacy saved-character validation and pre-SA staff fallback still require the loader. Changing event-argument semantics or loader timing needs a separate bounded change.

- source_spec: `spec-mvp-starting-world.md`
  summary: Failure-inject world bootstrap before considering an in-place partial-population recovery command (medium, unverified).
  evidence: Review hypothesized a constructor exception after the seed marker is claimed; no reachable exception was demonstrated. Current operations deliberately require a fresh isolated destination after failed bootstrap, preventing duplicated finite supplies. A controlled failure and saved partial-state reload would establish whether a more complex recovery path is needed.
