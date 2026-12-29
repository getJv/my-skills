# Scenarios

- User asks for a draft: inspect the entire base-to-head change and report only actual checks; do not write to GitHub.
- A PR body claims green CI but the exact head has pending checks: state pending rather than repeating the claim.
- A user asks whether to merge: route to audit; prose quality alone cannot establish safety.
