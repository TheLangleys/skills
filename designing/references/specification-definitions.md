# Specification definitions

Every specification has a design document at `docs/specifications/<slug>.yml` and a machine-readable definition beside it in the definition's native format. The default is one flat file per definition, named `<slug>.<name>.<format>`, with a format or version suffix after the slug:

```text
docs/specifications/configuration.yml
docs/specifications/configuration.schema.v1.json
docs/specifications/http-api.yml
docs/specifications/http-api.openapi.yml
docs/specifications/command-line.yml
docs/specifications/command-line.cli.json
docs/specifications/grpc-api.yml
docs/specifications/grpc-api/deck/v1/deck.proto
```

- **The native definition is the normative contract.** Generators and validators read it. Put contract rules that the format cannot enforce in its description or comment fields. When the contract changes, update the definition and keep the companion YAML aligned with it.
- **The companion `.yml` provides context and traceability.** Alongside its schema's required fields, keep it to an overview, scope, conformance checks, and links to the definition files and related documents. Put implementation mechanics in a technical design.
- **Flat definitions always add a suffix after the slug.** When a specification has several flat definition files, each starts with its slug and a distinguishing name, such as `configuration.client.schema.v1.json` and `configuration.service.schema.v1.json` beside `configuration.yml`. There is no `assets/` folder.
- **When the format's tooling fixes filenames or directories, preserve its native tree.** Put that tree in a folder named by the slug beside `<slug>.yml`, normally with that folder as its module root. For example, a proto package's directory and lower_snake_case filenames stay intact under `grpc-api/`. The folder holds only that native tree, never examples or fixtures.
- **Design-document tools select names.** Read only immediate `<slug>.yml` files whose names have no further dot; never descend into the `<slug>/` definition folders. This keeps a definition such as `http-api.openapi.yml` separate from `http-api.yml`.
- **Check examples against their definitions** as the [user documentation standard](../../standards/references/user-documentation.md#published-links) requires. Tests use those same files when they need valid examples.
- **Invalid fixtures belong in tests,** in the repository's test layout, with assertions for the validation errors they exercise.
- **Published reference is generated from the definitions.** Its pages live with the user documentation; published pages link to that reference as the [user documentation standard](../../standards/references/user-documentation.md#reference) requires.
