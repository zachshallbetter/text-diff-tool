# How text reaches the diff engine

The browser sends requests to Express. The CLI and library call the diff engine directly.

This diagram uses a source-linked model of the implementation. Update the projection when these source paths change.

- [src/frontend/hooks/useDiff.ts](../../../src/frontend/hooks/useDiff.ts)
- [src/server.ts](../../../src/server.ts)
- [src/cli.ts](../../../src/cli.ts)
- [src/index.ts](../../../src/index.ts)
- [src/core.ts](../../../src/core.ts)

From the repository root, run [GitHub Next Projections](https://github.com/githubnext/projections) 0.8.0 with an unused output path, then replace the checked-in image.

```sh
projections show -p diff-entry-points --trust --theme dark --fit --max-width 720 --max-height 480 --png /tmp/diff-entry-points.png
```
