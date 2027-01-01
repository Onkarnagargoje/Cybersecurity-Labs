# File integrity monitoring

AI-assisted lab for detecting changes to files in an authorized directory using SHA-256. Uses only a local test folder and does not modify it.

## Run
Create a test folder named demo with an ordinary sample text file. Store the baseline outside the monitored folder.

```sh
python integrity.py baseline demo > baseline.json
python integrity.py compare baseline.json demo
python -m unittest -v
```

Change one sample file yourself and rerun compare. It reports added, removed and changed paths.

## Analyst workflow
Validate baseline provenance, consider authorized software changes, record timestamps and obtain evidence using approved procedures. Investigate unexpected changes rather than treating a mismatch as proof of malware.

## Limitations
Snapshots are not real-time monitoring. A compromised baseline is not trustworthy. The exercise does not record ownership, access controls, processes or timestamps; it must not be used on sensitive or unauthorized directories.
