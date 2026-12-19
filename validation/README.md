# Validation evidence

The design-session evidence and independent first-pass reports are retained here as historical records. The current study's orientation correction is described in [Review-closeout.md](Review-closeout.md).

The original reports reference local paths from the frozen review snapshot. That temporary snapshot and its duplicate binary artifacts are retained in the original local workspace. The checked-in final models are under [models](../models), and the original supplied ZIP is under [references](../references).

[artifacts.sha256](artifacts.sha256) covers the organized documents, archived models, renders, offline viewer and reference input. Run the verification commands in the [reproduction guide](../docs/reproduction.md) for current checks.

The source rebuild and nominal geometry checks validate digital artifacts. Physical component fit, electrical compatibility, structural strength, link training, temperature, noise and real printer scaling remain unverified.

## Organization and source reconstruction

The [organization review](organization-review.md) and [independent QA](organization-qa.md) both reported zero P0/P1 findings against the organized archive commit. The [complete reconstruction record](organization-rebuild.json) records the supervisor's full render, CAD, PDF and browser rebuild, with per-part bounds matched against the preserved artifacts.

The repository had no configured CI checks during this delivery. The recorded verification commands and independent checks were executed locally. These reports cover the organization change separately from the earlier hardware concept review.
