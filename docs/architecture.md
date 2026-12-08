# Architecture

## Scope

A Python starter that tags text using a small, visible keyword list and counts categories. It is not a sentiment model and should not be used to make decisions about individuals.

## Design

The starter keeps domain logic in a small library and exposes a deterministic command-line example. Inputs and validation are explicit; no external service or credential is required.

## Production considerations

Before adapting this prototype for production, define persistence, authentication, observability, operational limits, threat model, and integration tests for the target environment.
