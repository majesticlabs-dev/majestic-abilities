---
name: litestream-coder
description: "Litestream backups for production SQLite databases."
---

# Litestream Coder

Litestream streams SQLite changes to S3-compatible storage. This skill covers Litestream 0.5 for Rails apps deployed with Kamal 2. For other Litestream topics, see the [upstream skills](https://github.com/benbjohnson/litestream-skills).

## Configuration

Create `config/litestream.yml`:

```yaml
snapshot:
  interval: 24h
  retention: 720h   # 30 days, for all databases; the default is 24h

dbs:
  - path: /rails/storage/production.sqlite3
    replica:
      type: s3
      bucket: ${BUCKET_NAME}
      path: sqlite/production
      endpoint: ${S3_ENDPOINT}   # for AWS S3, remove this line and S3_ENDPOINT in deploy.yml
      region: ${S3_REGION}
      access-key-id: ${LITESTREAM_ACCESS_KEY_ID}
      secret-access-key: ${LITESTREAM_SECRET_ACCESS_KEY}
      sync-interval: 5s
```

- Add a second entry for `production_queue.sqlite3`, with its own replica `path`, if queued jobs must survive a lost server. Do not replicate the cache or cable databases.
- Setting `endpoint` turns on path-style requests, so `force-path-style` is not needed.

### Migrate a 0.3 configuration

Litestream 0.5 ignores the 0.3 per-replica keys `retention`, `snapshot-interval` and `retention-check-interval`. It logs a warning and falls back to 24 hours of retention.

1. Replace the `replicas:` list with one `replica:` map per database.
2. Move retention to the top-level `snapshot:` block.
3. Run `kamal accessory reboot litestream`. `kamal deploy` does not update running accessories.
4. Search the logs for `unrecognized or duplicate key`. Any match means a setting is not applied.

The replica path can stay the same: 0.5.7 and later also restore 0.3 backups. The exception is Age encryption, which 0.5 does not support. Keep 0.3 to restore Age-encrypted backups.

## Kamal 2 Deployment

Add Litestream as an accessory in `config/deploy.yml`:

```yaml
accessories:
  litestream:
    image: litestream/litestream:0.5.21
    host: <SERVER_IP>
    cmd: replicate
    volumes:
      - "myapp_storage:/rails/storage"
    files:
      - config/litestream.yml:/etc/litestream.yml
    env:
      clear:
        BUCKET_NAME: myapp-backups
        S3_ENDPOINT: https://fsn1.your-objectstorage.com
        S3_REGION: fsn1
      secret:
        - LITESTREAM_ACCESS_KEY_ID
        - LITESTREAM_SECRET_ACCESS_KEY
```

- Use the same volume as the app. Mount it read-write: Litestream keeps its state beside the database, and a `:ro` mount stops replication.
- Do not use `litestream databases` as a health check. It only reads the configuration and passes while replication is failing.

In `.kamal/secrets`:

```bash
LITESTREAM_ACCESS_KEY_ID=$(op read "op://myproject/production-s3/access_key_id")
LITESTREAM_SECRET_ACCESS_KEY=$(op read "op://myproject/production-s3/secret_access_key")
```

## Verify Replication

```bash
kamal accessory exec litestream --reuse "litestream status"
kamal accessory exec litestream --reuse "litestream ltx -level all /rails/storage/production.sqlite3"
kamal accessory logs litestream --grep ERROR
```

`status` shows local state only. Check that `ltx` lists recent files on the replica and that the logs have no sync errors.

## Restore

`kamal accessory exec` without `--reuse` starts a new container with the accessory's volumes, configuration and secrets. The image's entrypoint is `litestream`, so pass only the subcommand.

### Test a restore

Do this monthly. It does not touch the live database:

```bash
kamal accessory exec litestream "restore -integrity-check quick -o /tmp/restore-test.sqlite3 /rails/storage/production.sqlite3"
```

### Replace the production database

1. Stop everything that has the database open, including a separate job role:

   ```bash
   kamal app stop
   kamal accessory stop litestream
   ```

2. On the server, move the old files aside. Litestream refuses to overwrite an existing database, and stale `-wal` or state files must not be paired with the restored one:

   ```bash
   docker run --rm -v myapp_storage:/s alpine sh -c 'cd /s && d="before-restore-$(date -u +%Y%m%dT%H%M%SZ)" && mkdir "$d" && for f in production.sqlite3 production.sqlite3-wal production.sqlite3-shm .production.sqlite3-litestream; do [ ! -e "$f" ] || mv "$f" "$d/"; done'
   ```

3. Restore. For a point in time, add `-timestamp 2026-01-15T10:30:00Z`:

   ```bash
   kamal accessory exec litestream "restore -integrity-check quick /rails/storage/production.sqlite3"
   ```

4. On the server, give the file back to the app user. Litestream runs as root; the default Rails image uses uid 1000:

   ```bash
   docker run --rm -v myapp_storage:/s alpine chown 1000:1000 /s/production.sqlite3
   ```

5. Start the app, check the data, then start Litestream:

   ```bash
   kamal app start
   kamal accessory start litestream
   ```

6. Delete the `before-restore-*` directory only after the owner confirms the restored data.

## VACUUM

Do not run `VACUUM` on a database while Litestream is replicating it. If space must be reclaimed:

1. Stop the app and the Litestream accessory.
2. Run `VACUUM`.
3. Run `kamal accessory exec litestream "reset /rails/storage/production.sqlite3"`. This clears local Litestream state and forces a new snapshot; existing remote backups stay.
4. Start the app and Litestream, then check replication.

Never swap in a `VACUUM INTO` copy while the app is running. Writes made during the copy are lost, and the old WAL is paired with the new file.
