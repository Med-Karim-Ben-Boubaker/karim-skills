## Destination

A spec for moving invoice generation out of the web app into a background service, ready for `/write-spec`.

## Notes

Domain: billing. Glossary in `GLOSSARY.md`.

## Decisions so far

- [Check whether our host offers a managed queue](issues/01-managed-queue.md): yes, a managed Postgres-backed queue, no new service to run.

## Not yet specified

- How customers see an invoice that is still being generated.

## Out of scope
