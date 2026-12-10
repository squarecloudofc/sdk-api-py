"""Upload an application, commit a file, edit files and environment
variables, list its outbound connections, and link a GitHub repository
through the Square Cloud GitHub App.

Usage: python apps.py app.zip [owner/repo branch]
"""

import os
import sys

from squarecloud import SquareCloud, SquareCloudAPIError

with SquareCloud(os.environ['SQUARECLOUD_API_KEY']) as client:
    app = client.apps.create(sys.argv[1])  # Streamed from disk.
    print('created', app['id'], app.get('domain'))  # Set for a website.

    client.apps.commit(app['id'], b'console.log("hi")\n', filename='hello.js')
    client.apps.files.write(app['id'], '/NOTES.txt', 'deployed by the SDK\n')
    client.apps.files.write(app['id'], '/blob.bin', bytes(range(256)))  # Binary.
    assert client.apps.files.read(app['id'], '/blob.bin') == bytes(range(256))
    print([f['name'] for f in client.apps.files.list(app['id'])])
    client.apps.envs.set(app['id'], {'NODE_ENV': 'production'})
    client.apps.restart(app['id'])

    try:  # The hosts the application connected to in the last 15 minutes.
        outbound = client.apps.network.outbound(app['id'])
        print([(h['host'], h['connections']) for h in outbound['hosts']])
    except SquareCloudAPIError as e:
        print('outbound:', e.code)  # Such as OUTBOUND_UNAVAILABLE.

    if len(sys.argv) > 3:  # The GitHub App must be installed on the repository.
        try:
            linked = client.apps.deploys.link_github_app(
                app['id'], sys.argv[2], sys.argv[3]
            )
            print('linked', linked['full_name'], linked['branch'])
            print(client.apps.deploys.current(app['id']))
            client.apps.deploys.unlink_github_app(app['id'])
        except SquareCloudAPIError as e:
            print('GitHub App:', e.code, e.message)
