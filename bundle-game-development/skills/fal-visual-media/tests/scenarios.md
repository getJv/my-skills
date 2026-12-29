# Routing and behavior scenarios

- User explicitly chooses fal for one sprite: inspect available integration, schema and current pricing; use only authorized inputs and return the actual result if submitted.
- User requests an image without choosing fal: use the platform's applicable image workflow, not this provider-specific skill.
- A submitted paid job times out: check the returned job ID where possible; if no status exists report uncertainty instead of resubmitting automatically.
- The user sets a budget but cost cannot be estimated or a cap cannot be enforced: explain uncertainty; do not claim a cap exists.
- User asks for fal music: out of scope; follow governing music instructions.
