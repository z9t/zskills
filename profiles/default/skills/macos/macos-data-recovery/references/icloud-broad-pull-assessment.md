# iCloud broad pull assessment notes

Use when a user asks for a “home-wide” or “Library-wide” iCloud pull during salvage.

Key observations from a recovery session:

- `brctl download $HOME` and `brctl download $HOME/Library` can fail with `BRCloudDocsErrorDomain Code=6` because those paths are outside a specific CloudDocs/app-library sync root.
- The practical broad Library pull is to enumerate `~/Library/Mobile Documents/*` app containers and run `brctl download` on each container root.
- Always compare dataless counts before and after; command acceptance alone does not prove any bytes materialised.
- A useful report shape is:
  - number of Mobile Documents app containers
  - top dataless buckets before
  - brctl accepted/nonzero/timeouts
  - top dataless buckets after
  - positive deltas
  - recent `bird`, `cloudd`, and `fileproviderd` materialisation/network log signals
- If counts do not move and logs show `NSURLErrorDomain Code=-1003`, `NSURLErrorDomain/-1001`, `downloadCancelled(byUser: false)`, `libfssync.MaterializationError`, or `materializationFailed`, say the broad pull was accepted but blocked below `brctl` at CloudKit/FileProvider/network/materialisation.
- Do not call the result complete. It is an assessment of what became resident/downloadable during the window.

Runnable helper:

- `scripts/mobile-documents-appwide-pull-assess.sh`
