---
name: atlas
description: Resolve a study source from an existing Course Learning Atlas manifest without building or publishing a site.
---

# Use Atlas as a source index

1. Find the selected course's source `course.json` in its own workspace. For a multi-course `site.json`, resolve the selected entry's `config` and `materials` relative to that file. Respect any explicit materials root. For a single course the usual default is `materials/` beside the manifest. Check local builder guidance if layouts differ.
2. Read JSON directly. Match `course.id` and `resources[].id`. Search title, topics, keywords, area and kind when given a phrase. Distinguish editions and preserve `historical` and `synthetic` flags. Do not mistake the framework's example course for the learner's course.
3. Resolve a string in `files[]` or the object's `path` under the selected materials root. Reject absolute paths, traversal and links escaping it. A preview may omit details. Assets are dependencies. Treat external-only entries as pointers and respect access limits.
4. Open the relevant source at the actual locator. For a catalog-only workspace, use the resource's `source[]` and corresponding `files[].url` as leads. Mark version or content gaps. If unavailable, return to ordinary course search.
5. In the course's private records store the course/resource IDs, relative source, version and verified page, figure or timestamp. A catalog entry cannot establish reading or performance.

Do not run a builder for lookup. Even a catalog reader can copy materials. Leave manifests, shared checkouts, site output and access controls unchanged.
