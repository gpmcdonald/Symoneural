# SyMoNeuRaL Governance And Authorization

## Purpose

This document resolves who may authorize deviations, architecture changes, and commercial/licensing changes.

## Roles

The existing company record defines:

- **Garrett** — engineering, architecture, development, and technical direction
- **Ben** — business perspective, customer needs, and commercial direction

## Technical Authorization

Garrett is the technical authority for:

- architecture changes
- build/source-policy changes
- hold-point changes
- runtime/interface freezes
- technical deviations
- driver/kernel/runtime modifications
- commissioning scope from a technical perspective

Coder, scripts, or automated tooling cannot self-authorize these changes.

## Commercial / Licensing Review

A change that materially affects commercial positioning, distribution rights, customer obligations, or licensing posture must be reviewed against SyMoNSays LLC commercial direction before release.

Technical work may identify the issue, but it must not silently redefine company obligations.

## Emergency Safety / Security Stop

Any operator may stop or disable a path that creates an immediate security, safety, or data-loss risk.

Stopping a risky path does not authorize a replacement architecture; restart/replacement still follows the normal approval process.
