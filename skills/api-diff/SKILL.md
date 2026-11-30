---
name: api-diff
description: Use when asked to show the diff of an OpenAPI or AsyncAPI in a pull request. Create a comment in a given pull request with the OpenAPI diff of the service, and a second comment with its AsyncAPI diff.
disable-model-invocation: true
argument-hint: '[pull request]'
---

The user wants you to add two comments on the given pull request to explain what the diff of the APIs of the service is based on the current pull request changes:

1. One comment with the diff of the OpenAPI (HTTP routes).
2. One comment with the diff of the AsyncAPI (message events: the topics the service receives and sends).

## OpenAPI comment

You should output a comment with the following format:

```markdown
<!-- OpenAPI diff -->

# Open API diff.

## Summary.

New routes added. Just the PATH.

## Open API Generated.

- The full OpenAPI generated as a file.

## Diff

- The full diff of OpenAPI from `master` and from the head of the current pull request branch. This should also be a file.
```

## AsyncAPI comment

You should output a second comment with the following format:

```markdown
<!-- AsyncAPI diff -->

# Async API diff.

## Summary.

New channels added. Just the channel address (topic name), and whether the service sends or receives it.

## Async API Generated.

- The full AsyncAPI generated as a file.

## Diff

- The full diff of AsyncAPI from `master` and from the head of the current pull request branch. This should also be a file.
```

If the service doesn't generate an AsyncAPI document (no `asyncapi` section in its nestoa config, or a nestoa version without AsyncAPI support), don't create the AsyncAPI comment and tell the user why.

## Unique comments

Each comment should appear only once in the pull request. Check whether a comment with the `<!-- OpenAPI diff -->` marker, and one with the `<!-- AsyncAPI diff -->` marker, already exist. If so, update them instead of creating new ones.

## Tools

To generate the OpenAPI and AsyncAPI documents, you may use [nestoa](https://github.com/algoan/nestoa):

```sh
nestoa .
```

When the `asyncapi` section is set in the nestoa config, nestoa writes the AsyncAPI document (`asyncapi.yaml` by default) next to `openapi.yaml` ([docs](https://github.com/algoan/nestoa/blob/main/docs/options/asyncapi.md)).

To do the OpenAPI diff, you may use [OAS diff](https://github.com/oasdiff/oasdiff).

OAS diff doesn't read AsyncAPI documents. To do the AsyncAPI diff, you may use the [AsyncAPI CLI](https://github.com/asyncapi/cli) `asyncapi diff` command (based on [`@asyncapi/diff`](https://github.com/asyncapi/diff), which classifies changes as breaking, non-breaking or unclassified).
