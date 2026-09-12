## Source Build And Provenance Policy

SyMoNeuRaL is built from source using a controlled and reproducible build process.

BitBake and the Yocto/OpenEmbedded build system are used to describe, fetch, configure, patch, compile, package, and reproduce software components.

`devtool` is used when developing or modifying software managed by the build system.

Every third-party source component used by SyMoNeuRaL must have its origin, version, license, source revision, build recipe, and local modifications tracked.

SyMoNeuRaL must not depend on undocumented binary software when a source-built and supportable alternative is available.

For each software component, the project records:

- component name
- upstream project
- upstream source location
- upstream version
- exact source revision or commit
- license
- license files
- copyright holder information when available
- source checksum
- BitBake recipe
- build dependencies
- runtime dependencies
- configuration changes
- SyMoNeuRaL patches
- SyMoNeuRaL source modifications
- reason for each modification
- resulting package or artifact
- hardware or runtime requirements

Local modifications must be maintained as tracked source changes or patches rather than undocumented edits to installed files.

Where practical, upstream source remains unmodified and SyMoNeuRaL-specific changes are maintained separately through BitBake recipes, configuration fragments, patches, or SyMoNeuRaL-owned source repositories.

The build system must be capable of identifying which source and modifications produced a particular SyMoNeuRaL software artifact.
