# Frame Gallery 0.1.0b20 validation

[Beta 0.1.0b20](https://github.com/volkue-tech/frame-gallery-ha/releases/tag/v0.1.0b20) focuses on sending artwork from Home Assistant. The standard preview and metadata describe the last successful send. They do not track the television after a slideshow change or standby.

## Scope

- The standard one-shot path remains available. In compatibility mode the app waits for an explicit new artwork request. Startup, idle ticks and legacy refresh commands do not initiate an observation or delivery in this mode. The former live sensor reports paused.
- Prior per-TV bindings, sending history and dashboard script interfaces are preserved. An old current.jpg is historical. No Home Assistant installation, hardware connection or physical no-wake test was performed for this release.
- The previous automatic observer is no longer dispatched. Historical modules and tests remain for regression analysis.

## Verified artifacts

[GitHub run 52154576843](https://github.com/volkue-tech/frame-gallery-ha/actions/runs/52154576843) ran the native Linux ARM64 and x86-64 checks on `be762599b5e8b974e5970c88fe40b43efa5eec19`. The [matching source package](https://github.com/volkue-tech/frame-gallery-ha/releases/tag/sources-v0.1.0b20) was checked before distribution. Its 627,128,320 bytes include 184 dependency archives and an exact project snapshot. SHA-256 `d19edc9b02d3ddb41ad75c16efd238838a1d880294ea54a877af46353d91df8f`.

The local host suite passed 6,315 tests with 16 platform skips. Each Linux image ran eight root-only tests separately. The memory checks covered 13 inputs twice each with a 1 GiB limit and 150 inspections per job.

| Archive | Tests including separate root checks | Peak virtual memory (MiB) | Inspection failures | Archive SHA-256 |
| --- | ---: | ---: | ---: | --- |
| native-aarch64-validation | 6323 + 8 | 771.4 | 0 | `c03c406238a776fde43cd6225d31abeb3ecf8c6bae0d221ef7145abf3d4ee042` |
| beta-aarch64-evidence | 6323 + 8 | 771.4 | 0 | `34dbaf2f3fd80555a2cb78735cae4958c176034e2d06db34d8df1c12ea40d1c4` |
| native-amd64-validation | 6323 + 8 | 767.9 | 0 | `f227b84c5e8f97f2bf093b7740ba381844508f35d675cb400ae5375d36288dcf` |
| beta-amd64-evidence | 6323 + 8 | 767.9 | 0 | `dad32b460ec6459d689c22a23dd076b1d87980a592c419581f349812d50f62ea` |

## Public images

- `ghcr.io/volkue-tech/frame-gallery-ha-aarch64@sha256:c6db4e1a0d70337ca6bc9eec49763a3fd38e4b74ea5738b116d8e084f4983028`
- `ghcr.io/volkue-tech/frame-gallery-ha-amd64@sha256:fcbde81c130a8a243146e1ead243212373674bf2836e9b631f4650ed3662aac4`

Both anonymous pulls matched the published tags and archived digests. Each isolated network-disabled image probe verified 124 runtime files with aggregate SHA-256 `cda65c629497de329df2221dbf35ebeed37075a17740777695f0ade66053a421`, 1,000 works and profiles, disabled observation and a single synthetic send callback despite a replay. Both signatures were verified against the exact commit and the publish.yml workflow on codex/commons-default. The two build approvals were disabled again.

The actual package inventories contain 62 Alpine packages on each architecture. The original D-186/D-187 counts in the historical notice paragraph refer to an earlier build. The current manifest includes 51 recipes and 64 upstream files with historical versions retained. Python 3.14.11 and python3-ndbm use PSF-2.0, libffi 3.8.3 and Expat 2.11.0 use MIT, and SQLite 3.54.1 uses the SQLite blessing.
