<p align="center">
  <a href="https://docs.squarecloud.app/en/sdks/introduction"><img alt="Square Cloud SDK for Python" src="https://cdn.squarecloud.app/png/github/cover/sdk-python.png" width="100%"></a>
</p>

<h1 align="center">Square Cloud SDK for Python</h1>

<p align="center"><code>squarecloud-api</code> is the official Python client for <a href="https://squarecloud.app/en">Square Cloud</a>, the all-in-one cloud hosting platform, sync and async. Deploy, control and monitor Discord bots, websites, APIs and databases from your own code.</p>

<div align="center">
  <a href="https://pypi.org/project/squarecloud-api/"><img alt="PyPI Version" src="https://img.shields.io/pypi/v/squarecloud-api"></a>
  <img alt="License" src="https://img.shields.io/pypi/l/squarecloud-api">
  <img alt="Downloads" src="https://img.shields.io/pypi/dm/squarecloud-api">
</div>

- **Zero runtime dependencies**, and one reused connection per thread.
- Runs on **Python 3.11+**, with a sync `SquareCloud` client, an async `AsyncSquareCloud` client and typed responses.
- Covers all **74 operations** of the Square Cloud API, checked against the pinned OpenAPI spec on every CI run.
- Uploads and snapshot downloads **stream** from and to disk, and realtime logs and status arrive through an **iterator** or `async for`.
- **One error type**, `SquareCloudAPIError`, for every API error, network failure and failed local check.

<table>
<tr>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/cloud-dark.png"><img alt="A cloud that takes an upload" src="https://cdn.squarecloud.app/png/github/tile/cloud-light.png" width="100%"></picture><br><b>Deploy</b><br>Create an application from a zip and commit new files.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/controls-dark.png"><img alt="Three applications with start, stop and restart buttons" src="https://cdn.squarecloud.app/png/github/tile/controls-light.png" width="100%"></picture><br><b>Control</b><br>Start, stop, restart and read the status.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/streams-dark.png"><img alt="Lines of a live log" src="https://cdn.squarecloud.app/png/github/tile/streams-light.png" width="100%"></picture><br><b>Follow in real time</b><br>Logs and usage as they happen.</td>
</tr>
<tr>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/databases-dark.png"><img alt="A database cylinder" src="https://cdn.squarecloud.app/png/github/tile/databases-light.png" width="100%"></picture><br><b>Databases</b><br>PostgreSQL, MySQL, MongoDB and Redis.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/snapshots-dark.png"><img alt="Snapshots on a timeline" src="https://cdn.squarecloud.app/png/github/tile/snapshots-light.png" width="100%"></picture><br><b>Snapshots</b><br>Create, download and restore.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/domains-dark.png"><img alt="An address bar with a padlock" src="https://cdn.squarecloud.app/png/github/tile/domains-light.png" width="100%"></picture><br><b>Domains and network</b><br>Custom domains, analytics and cache.</td>
</tr>
</table>

[Documentation](https://docs.squarecloud.app/en/sdks/py/client) · [Releases](https://github.com/squarecloudofc/sdk-api-py/releases) · [Migration guide](https://github.com/squarecloudofc/sdk-api-py/blob/main/MIGRATION.md)

Other official SDKs: [JavaScript and TypeScript](https://github.com/squarecloudofc/sdk-api-js) · [Go](https://github.com/squarecloudofc/sdk-api-go) · [Blob Storage for JavaScript](https://github.com/squarecloudofc/sdk-blob-js). No code to write? Use the [CLI](https://github.com/squarecloudofc/cli), the [GitHub Action](https://github.com/squarecloudofc/github-action) or the [VS Code extension](https://github.com/squarecloudofc/vscode-extension).

**On this page:** [Installation](#installation) · [API key](#api-key) · [Quick start](#quick-start) · [Configuration](#configuration) · [API](#api) · [Usage](#usage) · [Errors](#errors) · [Retries, timeouts and rate limits](#retries-timeouts-and-rate-limits) · [Development](#development)

## Installation

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/install-dark.png"><img alt="One command installs the SDK" src="https://cdn.squarecloud.app/png/github/band/install-light.png" width="100%"></picture></p>

```bash
pip install squarecloud-api
uv add squarecloud-api
poetry add squarecloud-api
```

Requires Python 3.11 or newer.

## API key

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/key-dark.png"><img alt="An API key, its scopes and what it can reach" src="https://cdn.squarecloud.app/png/github/band/key-light.png" width="100%"></picture></p>

Create one at [squarecloud.app/account/security](https://squarecloud.app/account/security). You can limit a key to scopes, such as `apps:read` or `apps:deploy`, and to specific applications or databases. A call outside those limits raises `SquareCloudAPIError` with 403 `MISSING_SCOPE` or `RESOURCE_NOT_ALLOWED`, and list calls return only the resources the key can see. An unknown, revoked or expired key gets 401 `ACCESS_DENIED`.

## Quick start

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/quick-dark.png"><img alt="Your code calls the API and the application is online" src="https://cdn.squarecloud.app/png/github/band/quick-light.png" width="100%"></picture></p>

```python
import os
from squarecloud import SquareCloud

with SquareCloud(os.environ['SQUARECLOUD_API_KEY']) as client:
    me = client.account.me()
    print(me['user']['name'], [app['name'] for app in me['applications']])

    app_id = me['applications'][0]['id']
    client.apps.restart(app_id)
    print(client.apps.logs(app_id))
```

The same calls with `await`:

```python
import asyncio
import os

from squarecloud import AsyncSquareCloud


async def main() -> None:
    async with AsyncSquareCloud(os.environ['SQUARECLOUD_API_KEY']) as client:
        statuses = await client.apps.status_all()
        print([s['id'] for s in statuses if s['running']])


asyncio.run(main())
```

More in [`examples/`](https://github.com/squarecloudofc/sdk-api-py/tree/main/examples): [apps](https://github.com/squarecloudofc/sdk-api-py/blob/main/examples/apps.py), [realtime](https://github.com/squarecloudofc/sdk-api-py/blob/main/examples/realtime.py), [snapshots](https://github.com/squarecloudofc/sdk-api-py/blob/main/examples/snapshots.py), [databases](https://github.com/squarecloudofc/sdk-api-py/blob/main/examples/databases.py), [workspaces](https://github.com/squarecloudofc/sdk-api-py/blob/main/examples/workspaces.py), [async client](https://github.com/squarecloudofc/sdk-api-py/blob/main/examples/async_client.py).

## Configuration

```python
import os

from squarecloud import BASE_URL, SquareCloud, __version__

client = SquareCloud(
    os.environ['SQUARECLOUD_API_KEY'],
    base_url=BASE_URL,  # the options are keyword-only; these are the defaults
    timeout=30.0,
    max_retries=2,
    transport=None,
    user_agent=f'squarecloud-sdk-py/{__version__}',
)
```

| Option | Default | Notes |
|---|---|---|
| `api_key` | required | Sent as is in `Authorization`. An empty or blank key raises `ValueError`. |
| `base_url` | `BASE_URL` = `https://api.squarecloud.app/v2` | A trailing `/` is removed. |
| `timeout` | `30.0` | Seconds each connect, send or read may take. A value of 0 or less disables every timeout, including the 120-second minimum of slow calls. See [Retries, timeouts and rate limits](#retries-timeouts-and-rate-limits). |
| `max_retries` | `2` | A negative value counts as 0. |
| `transport` | `HTTPTransport(timeout)` | Your own HTTP transport. See [Custom transport](#custom-transport). |
| `user_agent` | `squarecloud-sdk-py/<version>` | Replaces the whole `User-Agent` header. |

`AsyncSquareCloud` takes the same arguments. Both clients are safe to share between threads. Call `close()`, or use `with` or `async with`, to close their connections. The version is `squarecloud.__version__`.

### Custom transport

`transport=` accepts any callable `transport(method, url, headers, body, timeout, stream)` that returns an object with `status`, `read()`, `readline()` and `close()`. An `http.client.HTTPResponse` already has that shape. Use it for proxies, tracing or tests.

- `body` is `bytes`, an iterable of `bytes` chunks with `Content-Length` already in `headers`, or `None`.
- `timeout` is how many seconds each connect, send or read may take, raised to 120 for the calls the API holds open. It is `None` for uploads, large file writes and the realtime feed, so bound their connect yourself.
- `stream` means the caller reads the body bit by bit and may call `close()` from another thread to stop it.

The default `HTTPTransport(timeout)` bounds that connect for you. It asks for compressed responses on every call except the streamed ones, which are the realtime feed and snapshot downloads.

### Logging

The SDK logs each request at `DEBUG` on the `squarecloud` logger, with the method, path and status but never a body or a key. It attaches only a `NullHandler`:

```python
import logging

logging.basicConfig()
logging.getLogger('squarecloud').setLevel(logging.DEBUG)
```

## API

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/api-dark.png"><img alt="Typed calls to every part of the platform" src="https://cdn.squarecloud.app/png/github/band/api-light.png" width="100%"></picture></p>

Every application id can also be the composite `'<appId>-<workspaceId>'`, and every database id the composite `'<databaseId>-<workspaceId>'`, to act on a resource someone shared with you through a workspace. Optional arguments are keyword-only, except the `path` of `apps.files.list` and the `group` of `workspaces.members.update`.

| Group | Methods |
|---|---|
| `account` | `me()`, `snapshots(*, scope=None)` |
| `service` | `status()`, for which the API does not check the key, although the client still needs a non-empty one |
| `ai` | `chat(request)`, OpenAI-compatible, `decide(request)` |
| `apps` | `create(file)`, `get(id)`, `delete(id)`, `status_all(*, workspace_id=None)`, `status(id, *, raw=False)`, `start(id)`, `stop(id)`, `restart(id)`, `logs(id)`, `metrics(id, *, range=None)`, `realtime(id)`, `domains()`, `load_balancers()`, `commit(id, file, *, path=None, filename=None)` |
| `apps.deploys` | `set_webhook(id, access_token)`, `link_github_app(id, repository, branch)`, `unlink_github_app(id)`, `list(id)`, `current(id)` |
| `apps.envs` | `get(id)`, `set(id, envs)`, `replace(id, envs)`, `delete(id, keys)` |
| `apps.files` | `list(id, path=None)`, `read(id, path)` → `bytes`, `write(id, path, content)`, `move(id, path, to)`, `delete(id, path)` |
| `apps.snapshots` | `list(id)`, `create(id)`, `restore(id, name, version_id)` → `{'pending': bool}`, `restore_state(id)` |
| `apps.network` | `analytics(id, start, end, **filters)`, `errors(id, start, end, *, include_4xx=False)`, `logs(id, start, end)`, `performance(id, start, end)`, `dns(id)`, `set_domain(id, domain)`, `purge_cache(id)`, `outbound(id)` |
| `databases` | `create(name, *, type, version, memory)`, `get(id)`, `update(id, *, name=None, ram=None)`, `delete(id)`, `start(id)`, `stop(id)`, `status(id, *, raw=False)`, `metrics(id, *, range=None)`, `status_all(*, workspace_id=None)`, `certificate(id)`, `reset_credentials(id, 'password' \| 'certificate')` → the new password, or `''` |
| `databases.snapshots` | `list(id)`, `create(id)`, `restore(id, name, version_id)` → `{'pending': bool}`, `restore_state(id)` |
| `workspaces` | `create(name)`, `list()`, `get(id)`, `update(id, *, name=None, icon=<unset>)`, `delete(id)`, `leave(id)` |
| `workspaces.members` | `add(workspace_id, code, group, *, expires_at=None)`, `update(workspace_id, member_id, group=None, *, expires_at=<unset>, alerts=None)`, `remove(workspace_id, member_id)`, `invite_code()` |
| `workspaces.apps` | `add(workspace_id, app_id)`, where `app_id` can be a list of up to 20 ids, `remove(workspace_id, app_id)` |
| `workspaces.databases` | `add(workspace_id, database_id)`, where `database_id` can be a list of up to 20 ids, `remove(workspace_id, database_id)` |
| client | `download_snapshot(url, dest)`, `close()` |

`AsyncSquareCloud` has the same groups and methods, and each one returns a coroutine that runs the sync call in a worker thread. The exceptions are `close()`, which is sync, and `apps.realtime(id)`, which returns an `AsyncRealtime` for `async for`.

Responses are `TypedDict`s from `squarecloud.types`. They are plain dicts that keep any field the API adds later. Field names are the API's own, such as `created_at`, `content_type` and `include_4xx`, so the [API reference](https://docs.squarecloud.app/en/api-reference/introduction) applies as is. A string result is never `None`. It is `''` when the API sends nothing.

- `start` and `end` take an ISO 8601 string, which is sent as is, or a `datetime`, which is sent in UTC. A naive `datetime` is read as local time.
- The `analytics` filters are keyword-only: `country`, `ip`, `path`, `status`, `os`, `browser`, `protocol`, `referer`, `provider`, `content_type` and `bot`. `provider` takes the `'NAME (ASN)'` form that the `providers` buckets report, such as `provider='GOOGLE (15169)'`. An invalid filter is 400 `INVALID_FILTER`.
- `apps.network.analytics`, `errors` and `performance` return `None` for a window with no traffic.
- `metrics()` returns points newest first. By default it covers 24 hours with one point every 5 minutes, or every 10 minutes for applications below 512 MB. `range='7d'` gives hourly points with the hour's peaks in `cpu_max` and `ram_max` on Pro and Enterprise plans, for databases and for applications of 512 MB or more. Other plans and smaller applications get the 24-hour answer without an error, and an unknown `range` is 400 `INVALID_PARAMETERS`. `disk` (bytes read and written, like `net`) and `storage` are `None` on a point without a reading.
- `status()` formats `cpu` and `ram` as strings such as `'120.4MB'`. With `raw=True` they are numbers.
- `workspaces.update` and `workspaces.members.update` send only what you pass. `icon=None` removes the icon and `expires_at=None` removes the member's deadline, while leaving them out keeps them as they are. A deadline is a date such as `'2026-12-31'`, which means midnight UTC, a date and time with its zone, or a `datetime`, which is sent in UTC. An API key that adds a member or changes a role must hold the scopes of that role, or the call fails with 403 `SCOPE_NOT_GRANTABLE`. A list of ids in `workspaces.apps.add` or `workspaces.databases.add` is shared all or nothing.
- `databases.get` leaves out `port` for a workspace member with the view or manager role. A new `ram` in `databases.update` restarts PostgreSQL, MySQL and Redis, and the most is 32768 MB.
- `apps.network.outbound()` lists the hosts the application connected to in the last 15 minutes, website or not. It fails with 409 `OUTBOUND_UNAVAILABLE` when Square Cloud does not record the application's outbound connections.
- Environment variable values can span several lines. `apps.envs.set` and `apps.envs.delete` fail with 409 `ENV_FILE_UNPARSEABLE` when the `.env` file cannot be read, and `apps.envs.replace` rewrites it.
- `ai.decide()` answers typed questions about some content: yes or no (`'noul'`), one of several options (`'choice'`) or a level on a scale (`'score'`), each with its probabilities.
- `apps.network.set_domain()` fails with 403 `DOMAIN_NOT_VERIFIED` the first time your account uses a domain. Create the TXT record that `message` gives, then make the same call again. After that, `apps.network.dns()` lists the records to create, with what public DNS holds for each TXT in `observed`. The domain is ready once every record that is neither `fallback` nor `optional` is `active`.
- `ai.chat()` reads the whole reply at once. This SDK does not stream, so a request with `'stream': True` fails with `UNKNOWN_ERROR`.

## Usage

### Uploads

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/uploads-dark.png"><img alt="A zip goes up and the application is online" src="https://cdn.squarecloud.app/png/github/band/uploads-light.png" width="100%"></picture></p>

`apps.create` and `apps.commit` take a path, `bytes` or a binary file object, and stream it, so a path or a seekable file is never loaded into memory. A commit unpacks a `.zip` into `path`, the application root by default. Any other file lands at `path/<filename>`. The filename is `filename=`, else the file's own name, else `app.zip` on create and `commit.zip` on commit. A file over 100 MB fails locally with `FILE_TOO_LARGE` before anything is sent. Uploads have no timeout.

```python
created = client.apps.create('bot.zip')
client.apps.commit(created['id'], 'patch.zip', path='/src')
client.apps.commit(created['id'], b'print(1)', path='/src', filename='main.py')
```

### Files

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/files-dark.png"><img alt="Read, change and save the files of an application" src="https://cdn.squarecloud.app/png/github/band/files-light.png" width="100%"></picture></p>

```python
client.apps.files.write(app_id, '/config.json', '{"debug": false}')  # str or bytes
data: bytes = client.apps.files.read(app_id, '/config.json')
client.apps.files.move(app_id, '/config.json', '/config.old.json')
```

A `str` is sent as text. `bytes` are sent base64-encoded, which keeps binary content intact and takes about 1.33 times the size on the wire. Empty content (`''` or `b''`) creates an empty file. Content over 10 MB fails locally with `FILE_TOO_LARGE`, and content over 1 MiB is sent without a timeout, like an upload. Content the API cannot decode is 400 `INVALID_CONTENT`. `read` always asks for base64 and returns the decoded `bytes`, and a file over 10 MB is 413 `FILE_TOO_LARGE`. Reads fail with 429 `RATE_LIMITED` when 4 of them are already in progress for your account, which clears as soon as one ends, so read files a few at a time. Writing a website's configuration file without a `SUBDOMAIN` is 400 `SUBDOMAIN_REQUIRED`. A workspace member with the maintain role or a lower one does not see the application's restricted files, such as `.env` files and the configuration file, and gets 403 `PERMISSION_DENIED` when moving or deleting a directory that holds one. `list` of a missing directory is 404 `FILE_NOT_FOUND`, and a protected path is 403 `BLOCKED_PATH`. `move` never replaces anything: when the new path already exists, it is 409 `DESTINATION_EXISTS`. Paths are at most 256 characters.

### Snapshots

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/update-dark.png"><img alt="A snapshot, the new version and the application online again" src="https://cdn.squarecloud.app/png/github/band/update-light.png" width="100%"></picture></p>

`create` returns `{'pending': True}` while the API is still generating the snapshot, which it signals with HTTP 202 `SNAPSHOT_PROCESSING`. The snapshot then appears in `list` on its own, usually within 2 minutes. Poll `list` and do not call `create` again, because it allows one call every 3 minutes and each call counts against your plan's daily snapshot quota. An API key without `snapshots:read` gets `{'pending': False}` with `url` and `key` set to `''`. An application with more than 10 GB of files fails with 404 `SNAPSHOT_TOO_LARGE`.

`restore` returns `{'pending': True}` when the restore is not done after about 90 seconds, which the API signals with HTTP 202 `SNAPSHOT_RESTORE_PROCESSING`. The restore keeps running in the background. Follow it with `restore_state` and do not call `restore` again. `restore_state` reports `queued` or `running` with the current `step`, then `success`, or `error` with a `code`, for 1 hour after the restore ends, and `none` when there is no recent restore. It allows 30 calls per minute.

```python
import time

snapshot = client.apps.snapshots.create(app_id)
if not snapshot['pending']:
    client.download_snapshot(snapshot['url'], 'snapshots/')  # -> snapshots/<name>.zip

latest = max(client.apps.snapshots.list(app_id), key=lambda s: s['modified'])
client.download_snapshot(latest['url'], 'snapshots/')

restored = client.apps.snapshots.restore(app_id, latest['name'], latest['version_id'])
if restored['pending']:
    state = client.apps.snapshots.restore_state(app_id)
    while state['state'] in ('queued', 'running'):
        time.sleep(5)
        state = client.apps.snapshots.restore_state(app_id)
    print(state['state'], state.get('code', ''))  # success, or error with a code
```

Each listed snapshot carries the API's `version_id`, which `restore` needs, and a signed download `url`, both passed through as sent. The `url` from `create` is valid for 1 hour. Listings are cached, so a listed `url` can have as little as about 15 minutes left, and listing again gives a fresh one. When snapshot storage cannot answer, a listing fails with 503 `SNAPSHOTS_UNAVAILABLE`, so try again in about 30 seconds.

A restore can fail with 400 `MISSING_PARAMETERS`, `INVALID_SNAPSHOT_ID` or `INVALID_VERSION_ID`, and on databases also with `SNAPSHOT_DATABASE_MISMATCH`. It can fail with 404 `APP_NOT_FOUND`, `DATABASE_NOT_FOUND`, `SNAPSHOT_NOT_FOUND`, `SNAPSHOT_RESTORE_FAILED`, `SNAPSHOT_CORRUPT`, `RESTORE_INTERRUPTED` or `CONTAINER_NOT_FOUND`, with 409 `RESTORE_IN_PROGRESS` or `SNAPSHOT_IN_PROGRESS`, with 409 `CONTAINER_TEMPORARILY_SUSPENDED` for a suspended application or `UPGRADE_IN_PROGRESS` for a database that is moving to a new version, with 413 `PAYLOAD_TOO_LARGE`, and with 503 `CLUSTER_MAINTENANCE_TRY_LATER`, which snapshot `create` can return too, or `SNAPSHOTS_UNAVAILABLE`. You can restore as many times a day as your plan takes daily snapshots, counting applications and databases together. Past that, a restore fails with 429 `DAILY_RESTORES_LIMIT_REACHED`, and trying again is useless until 24 hours after the first of them.

`download_snapshot` never sends your API key with the download. It streams to a `.part` file next to the target and renames it once complete, and each read waits at most `timeout`.

### Realtime

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/realtime-dark.png"><img alt="Live logs and usage from the application" src="https://cdn.squarecloud.app/png/github/band/realtime-light.png" width="100%"></picture></p>

```python
with client.apps.realtime(app_id) as stream:
    for event in stream:
        if event['event'] == 'logs':
            print(event['stream'], event['line'])  # stdout | stderr
        elif event['event'] == 'status':
            print(event['status'].get('cpu'))  # always the full, merged state
        else:  # 'system' or 'error'
            print(event['data'])  # a code such as REALTIME_DISCONNECTED
```

Every event has `event`, `data` (the raw text of the event) and `id`. The HTTP status is checked before any event, so 429 `REALTIME_MAX_CONNECTIONS` raises right away. If the connection drops, or the API hands the feed over with `REALTIME_RECONNECT`, the feed reopens on its own up to 3 times in a row, and a `logs` or `status` event resets that count. It opens at most once every 5.5 seconds, to stay under the API's limit of one open every 5 seconds. Past 3 reopens it raises `NETWORK_ERROR`.

The client's `timeout` applies only until the feed opens. The loop ends when the API closes the feed after its 10-minute limit, on `REALTIME_DISCONNECTED`, or when you call `stream.close()`, which is safe from any thread and also stops a wait. With `AsyncSquareCloud`, use `async with client.apps.realtime(app_id) as stream:` and `async for event in stream:`. Each account can have up to 5 open feeds, and each application up to 30.

### GitHub deploys

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/github-dark.png"><img alt="A push on GitHub puts the new version online" src="https://cdn.squarecloud.app/png/github/band/github-light.png" width="100%"></picture></p>

```python
# A GitHub webhook, for pushes and published releases: returns its URL ('' when removed with '@')
url = client.apps.deploys.set_webhook(app_id, 'ghp_xxx')

# Or the Square Cloud GitHub App
repo = client.apps.deploys.link_github_app(app_id, 'octocat/hello-world', 'main')
print(repo['id'], repo['full_name'], repo['branch'])

current = client.apps.deploys.current(app_id)  # {} when nothing is set
client.apps.deploys.unlink_github_app(app_id)
```

Linking needs the `apps:deploy` scope and a GitHub account connected to Square Cloud, or it fails with 403 `GITHUB_NOT_CONNECTED`. The repository must belong to a GitHub App installation that your connected GitHub account holds, or it fails with 403 `REPOSITORY_NOT_AVAILABLE`. That account also needs write access to the repository, or it fails with 403 `REPOSITORY_PERMISSION_REQUIRED`. 502 `FAILED_TO_FETCH` means GitHub did not confirm the branch, and it is safe to try again.

A repository and branch can be linked to only one application across all accounts. Another link fails with 409 `REPOSITORY_BRANCH_ALREADY_CONFIGURED`, and the other application's id appears in `message` only when that application is yours. To link again, unlink first, or the call fails with 400 `GIT_ALREADY_CONFIGURED`. Unlinking without a link fails with 400 `GIT_NOT_CONFIGURED`. Link and unlink share a limit of 3 calls per minute. In a workspace, `deploys.list` needs the manager role or above.

## Errors

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/errors-dark.png"><img alt="One error type, with its code and message" src="https://cdn.squarecloud.app/png/github/band/errors-light.png" width="100%"></picture></p>

Every API and network failure raises `SquareCloudAPIError` with `status`, `code`, `message`, `method`, `path` and `cause`. The `path` looks like `'/v2/apps/...'` and never includes the query string. Local file problems, such as a missing upload path or a download destination you cannot write to, raise `OSError`.

```python
from squarecloud import SquareCloudAPIError

try:
    client.apps.start(app_id)
except SquareCloudAPIError as e:
    print(e)  # POST /v2/apps/<id>/start: HTTP 404 APP_NOT_FOUND
    if e.code == 'MISSING_SCOPE':
        ...
```

- When no response arrives, `status` is `0` and `code` is `NETWORK_ERROR`, with the original exception in `cause`, or `TIMEOUT`.
- When a local check stops the call before anything is sent, `status` is `0` and `code` is `FILE_TOO_LARGE`, or `INVALID_ID` for an id that is empty, `.` or `..`.
- `message` is the server's explanation, or `''` when it sent only a code. A body without a code, such as a proxy page or a failed snapshot download, gives `UNKNOWN_ERROR` with the server's message when it sent one and `HTTP <status>` otherwise. A successful response whose body is not JSON gives `UNKNOWN_ERROR` with `Invalid JSON in HTTP <status> response`.
- A refused start, stop or restart is a 409 with only a code, so `message` is `''`. The code is `CONTAINER_ALREADY_STARTED`, `CONTAINER_ALREADY_STOPPED`, `CONTAINER_TEMPORARILY_SUSPENDED` (applications only), `CONTAINER_NOT_FOUND`, `CONTAINER_INSUFFICIENT_DISK_SPACE`, `CONTAINER_NETWORK_CONFLICT`, `ACTION_FAILED` or `RESTORE_IN_PROGRESS`. These are errors, so check `e.code` when a resource that is already started or stopped is fine for you. A 503 `ACTION_FAILED` is different: Square Cloud could not confirm the action, which may still have happened, so check the status before you try again.
- 409 `RESTORE_IN_PROGRESS` also answers a delete, start, stop, restart or snapshot `create` while a restore runs. A database also answers 409 `UPGRADE_IN_PROGRESS` while it moves to a new version. Try again when it ends.
- A successful response whose body is `{"status": "error"}` also raises.
- Errors from `ai.chat()` and `ai.decide()`, including authentication, 429 and 503, carry the lowercase `code` of the OpenAI format, such as `access_denied`, `upgrade_required`, `rate_limit_exceeded`, `server_overloaded` or `database_unavailable`, or its `type` when there is no code.
- The `SquareCloudAPIError` docstring lists every known API code. The API can add codes, so treat an unknown code as a generic failure of its HTTP status.
- `str(e)` is `<METHOD> <path>: HTTP <status> <CODE>: <message>`. The `HTTP <status>` part is left out when the status is `0`, and the `: <message>` part when the message is empty.

## Retries, timeouts and rate limits

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/retries-dark.png"><img alt="A call that waits, tries again and works" src="https://cdn.squarecloud.app/png/github/band/retries-light.png" width="100%"></picture></p>

- **Timeouts.** `timeout`, 30 seconds by default, applies to each connect, send and read. Calls the API holds open wait at least 120 seconds: `start`, `stop` and `restart` of applications and databases, `databases.create`, `databases.reset_credentials`, and snapshot `create` and `restore`. So do `ai.chat()` and `ai.decide()`, which answer within 90 seconds or fail with 503 `server_overloaded`. A larger `timeout` wins, and a `timeout` of 0 or less disables every timeout, including that minimum. Uploads and `files.write` calls over 1 MiB have no timeout, and `realtime()` is timed only until it opens.
- **Retries.** The SDK retries only what is safe to repeat, up to `max_retries` times, which is 2 by default. It retries network errors on `GET`, including a body cut off mid-read, realtime opens, and `download_snapshot()` before the download starts. It also retries 503 `ANALYTICS_BUSY` on any method, and 503 `DATABASE_UNAVAILABLE` on `GET`. Each wait is 500 ms × 2ⁿ, where n counts the retries from 0, capped at 8 seconds and randomly shortened by up to half.
- **Never retried.** Timeouts, any 429, the AI's 503 `server_overloaded` (safe for you to retry), 503 `SNAPSHOTS_UNAVAILABLE`, `CLUSTER_MAINTENANCE_TRY_LATER` and `ACTION_FAILED`, and 409 `RESTORE_IN_PROGRESS`, `UPGRADE_IN_PROGRESS`, `SNAPSHOT_IN_PROGRESS` and `ENV_BUSY`. `ENV_BUSY` means another write to the environment variables is in progress. `DATABASE_UNAVAILABLE` is not retried on other methods because the change may already have been applied, so retrying an idempotent call such as `files.write`, `envs.replace` or `stop` is up to you.
- **Rate limits.** Every account has a global limit of requests per minute, set by its plan ([values](https://docs.squarecloud.app/en/api-reference/limitations-and-restrictions)). Going over it, or over the limit of a single call, returns 429 `RATE_LIMITED` or `KEEP_CALM`. `RATE_LIMITED` can block the account, API key or IP for about 30 minutes, and it is also the limit of the `apps.network` calls and of `account.snapshots()`. `apps.logs` takes one read every 5 seconds per application and 60 a minute in all, so follow live logs with `apps.realtime`. The SDK never retries a 429, because the wait can be as long as 30 minutes.

## Development

```bash
uv sync
uv run ruff format --check && uv run ruff check && uv run mypy && uv run pytest   # offline
uv build
```

The offline suites use a mock transport or a loopback server and never reach the API. The live suite runs all 74 operations against the real API:

```bash
SQUARECLOUD_API_KEY=... uv run pytest -m live -s
```

> **Warning:** the live suite creates and deletes real resources on the key's account: an application, a database and a workspace named `sdk-live-py-<timestamp>`. It is skipped without `SQUARECLOUD_API_KEY` and never runs in CI.

## Contributing

Issues and pull requests are welcome at [squarecloudofc/sdk-api-py](https://github.com/squarecloudofc/sdk-api-py).

## License

MIT, see [LICENSE](https://github.com/squarecloudofc/sdk-api-py/blob/main/LICENSE).

## Authors

Maintained by [Square Cloud](https://squarecloud.app).

Contributors:

- Robert Nogueira ([@robert-nogueira](https://github.com/robert-nogueira))
- Jhonatan Jeferson ([@Jhonatan-Jeferson](https://github.com/Jhonatan-Jeferson))

<p align="center">
  <a href="https://squarecloud.app/en/signup"><img alt="Square Cloud: all-in-one cloud hosting. Applications, databases, storage, network and AI in one place" src="https://cdn.squarecloud.app/png/github/cover/footer-en.png" width="100%"></a>
</p>
