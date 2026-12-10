"""Create a workspace, share an application and optionally a database with it,
and act on the shared resources through their composite ids.

Usage: python workspaces.py <app_id> [database_id]
"""

import os
import sys

from squarecloud import SquareCloud

app_id = sys.argv[1]
database_id = sys.argv[2] if len(sys.argv) > 2 else None
with SquareCloud(os.environ['SQUARECLOUD_API_KEY']) as client:
    ws = client.workspaces.create('team')
    try:
        client.workspaces.update(ws['id'], icon={'name': 'rocket', 'color': 'teal'})
        client.workspaces.apps.add(ws['id'], [app_id])  # One id or up to 20.
        shared = f'{app_id}-{ws["id"]}'  # The composite id of the shared application.
        print(client.apps.status(shared)['running'])
        if database_id:
            client.workspaces.databases.add(ws['id'], database_id)
            shared_db = f'{database_id}-{ws["id"]}'
            print(client.databases.get(shared_db)['name'])
            print(client.databases.status_all(workspace_id=ws['id']))
            client.workspaces.databases.remove(ws['id'], database_id)
        print('share this code with an owner:', client.workspaces.members.invite_code())
        client.workspaces.apps.remove(ws['id'], app_id)
    finally:
        client.workspaces.delete(ws['id'])
