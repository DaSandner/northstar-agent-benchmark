# Northstar Agent Benchmark — Pilot Report

This page is the canonical report for the fictional Northstar benchmark. It is intentionally published before results so the method is fixed before measurements begin.

## Question

Does parallel execution improve quality or only reduce wall time? Does a Neon coordinator with Helium workers provide a better cost/quality tradeoff than homogeneous Neon workers?

## Arms

1. Neon Solo
2. Neon Swarm
3. Neon + Helium Swarm

## Tasks

Tasks 001–003 measure code work. Task 004 is a separate UI track with fixed viewports and a blind visual/accessibility review.

## Measurements

We will record correctness, reviewer score, wall time, total input/output/reasoning tokens, tool calls, retries, diff size, and cost or quota where available.

## Current status

Baseline frozen at commit `8c05f39129f3d919a100a5a89ec61f02c275d130`. Repetition 2 is complete with all 12 runs passing their reported visible checks. See `benchmark/results/pilot-2026-12-20-repetition-2.md` for the measured table and telemetry limits. The first pilot remains at `benchmark/results/pilot-2026-12-20.md`.
