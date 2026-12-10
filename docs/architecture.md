# Architecture

Current original component: a Python timeline validator. Upstream projects remain separate pinned submodules; no renderer integration is claimed yet.

```mermaid
flowchart TD
 A[Scene plan JSON] --> B[Timeline validator]
 B --> C[Validated storyboard]
 C -. planned .-> D[Renderer adapters]
 D -. planned .-> E[Audio and captions]
 E -. planned .-> F[Video export and quality checks]
```

The validator uses only the Python standard library. Future adapters should isolate external processes, validate inputs and respect each upstream license.
