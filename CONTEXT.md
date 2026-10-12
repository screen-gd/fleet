# Fleet terms

- **Registry**: the selected skills, their source references, and activation policy in `registry.json`.
- **Managed skill**: a canonical skill folder under `skills/`. Edit it here; installed paths point to it.
- **Machine**: a host profile under `machines/`. Only `loq` is configured.
- **Installed path**: a supported agent discovery directory linked to a managed skill. It is not a second editable copy.
- **Adapted copy**: a local skill whose behavior was already customized, or an upstream entry point ported for this setup. Its fingerprint records the actual content; an upstream commit is a reference, not a claim that the copy is unchanged.
- **Marginal**: a C-tier workflow kept available for deliberate use.
- **Excluded**: a D/X skill or a pstack workflow superseded by Matt. Its audit record is retained, but it is not in the managed skill set.
