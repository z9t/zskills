# Continuous Buildout Mode

Use this reference when the user explicitly asks to "keep going", "don't stop", "push along", or otherwise authorizes continued Kanban execution across routine local profile/docs/skill/spec work.

## Pattern

1. Encode the user's continuous-execution instruction directly into a parent/coordinator card.
2. Assign the parent to the umbrella coordinator (`soop` for cross-department work), not the subject department, when multiple lanes may be involved.
3. Keep proceeding through safe routine work without asking for permission at each step:
   - create/update local profile skeletons from approved specs;
   - copy/adapt real existing skills into profile-local skill directories;
   - write interface docs, templates, reports, and progress summaries;
   - refresh org README/spec docs from already-reviewed alignment packs;
   - create child cards for relevant departments;
   - run profile/config/skill validation;
   - document gaps as backlog or follow-up cards.
4. Require backups before profile mutations and validation after each mutation.
5. Write a progress report path into the card so the human can inspect state later without asking the agent to reconstruct it from memory.

## Hard stops

Continuous mode does not override hard gates. Block or route to the owning reviewer when work would touch:

- secrets, tokens, cookies, OAuth stores, `.env`, account exports, browser session stores, or raw customer/customer-list data;
- live platform/API/CRM/site/DNS/integration mutations;
- customer data upload/export/sync/enrichment/send/suppression operations;
- destructive deletes of source docs, sessions, transcripts, archives, profiles, or unknown files;
- unclear skill/profile mechanics after inspection;
- new security authority beyond already-approved guardrails.

## Reporting language

When reporting back, distinguish:

- currently running parent card;
- completed child cards;
- blocked hard gates;
- safe follow-up cards created automatically;
- artifact paths and validation evidence.

Avoid stopping with "next we should..." if the requested continuous mode authorizes the next routine card. Create/dispatch the next card, then report its ID and status.
