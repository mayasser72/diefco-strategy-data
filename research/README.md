# Agent research reports

Every file in this tree is a research report produced by a data or asset agent.
The rule for the whole tree: **a number without a source does not belong here.**

## Tagging

Each row or field carries one of these four labels, in the file itself:

| Label | Meaning |
|---|---|
| `SOURCED` (منقول موثّق) | Read off a 2012/2013 card, table or frame, with the source recorded next to it |
| `INFERRED` (مستنتج) | Derived from a sourced value by a stated rule (unit conversion, ratio). The rule must be written down |
| `DESIGNED` (مصمّم عندنا) | Ours. Never presented as the original's number |
| `MISSING` | The source has no figure. Stays empty; never filled by a guess |

## Platform

The platform a value came from is recorded with it: `facebook-2012`, `facebook-2013`,
`facebook-2015`. Mobile-build material is excluded on Mohamed's instruction.

## Conflicts

Two sources that disagree are recorded **side by side**. Nothing is merged, averaged
or silently overwritten. The conflict gets its own note naming both sources.

## Layout

| Folder | Holds |
|---|---|
| `waves/` | Wave composition and its sources |
| `units/` | Ground and air unit numbers |
| `economy/` | Resource, building and production sources |
| `defence/` | Tower sources |
| `names/` | Arabic name glossary |
| `progression/` | Star curve and upgrade material |
| `document/` | The plan document |

`gameplay/` holds the earlier mechanic research (aircraft roles, air shadow measurement,
card readings, the 2012 attack video).
