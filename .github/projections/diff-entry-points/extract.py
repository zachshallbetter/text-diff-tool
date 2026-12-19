"""Describe the source paths that support the README diagram."""

from projections import result

entities = [
    {
        "id": "browser",
        "kind": "client",
        "label": "Browser UI",
        "evidence": [
            {
                "kind": "file",
                "source": "src/frontend/hooks/useDiff.ts"
            }
        ]
    },
    {
        "id": "api",
        "kind": "interface",
        "label": "Express API",
        "evidence": [
            {
                "kind": "file",
                "source": "src/server.ts"
            }
        ]
    },
    {
        "id": "cli",
        "kind": "interface",
        "label": "CLI",
        "evidence": [
            {
                "kind": "file",
                "source": "src/cli.ts"
            }
        ]
    },
    {
        "id": "library",
        "kind": "interface",
        "label": "Library exports",
        "evidence": [
            {
                "kind": "file",
                "source": "src/index.ts"
            }
        ]
    },
    {
        "id": "core",
        "kind": "engine",
        "label": "Diff engine",
        "evidence": [
            {
                "kind": "file",
                "source": "src/core.ts"
            }
        ]
    }
]

relationships = [
    {
        "id": "browser-api",
        "kind": "HTTP",
        "from": "browser",
        "to": "api"
    },
    {
        "id": "api-core",
        "kind": "calls",
        "from": "api",
        "to": "core"
    },
    {
        "id": "cli-core",
        "kind": "calls",
        "from": "cli",
        "to": "core"
    },
    {
        "id": "library-core",
        "kind": "exports",
        "from": "library",
        "to": "core"
    }
]

result(schema="dag/v0", entities=entities, relationships=relationships)
