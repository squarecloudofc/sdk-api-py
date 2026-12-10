"""The ``workspaces`` group and its nested ``members``, ``apps`` and
``databases`` groups."""

from __future__ import annotations

import builtins
from collections.abc import Iterable
from typing import TYPE_CHECKING, Any, Literal

from .. import types as t
from .._group import _aio, _AsyncGroup, _Group
from .._wire import _UNSET, Time, _iso, _q, _Unset

if TYPE_CHECKING:
    from ..client import SquareCloud


def _ids(body: dict[str, Any], one: str, ids: str | Iterable[str]) -> dict[str, Any]:
    """Send one id as ``<one>Id`` and an iterable of ids as ``<one>Ids``."""
    if isinstance(ids, str):
        return {**body, f'{one}Id': ids}
    return {**body, f'{one}Ids': list(ids)}


class Workspaces(_Group):
    """Create and manage workspaces, where you share resources with others.

    Reach it as ``client.workspaces``. Its nested groups are ``members``,
    ``apps`` and ``databases``. Members reach a shared application through
    the ``apps`` group with the composite id ``'<appId>-<workspaceId>'``,
    and a shared database through the ``databases`` group with
    ``'<databaseId>-<workspaceId>'``.
    """

    def __init__(self, client: SquareCloud) -> None:
        super().__init__(client)
        self.members = Members(client)
        self.apps = WorkspaceApps(client)
        self.databases = WorkspaceDatabases(client)

    def create(self, name: str) -> t.WorkspaceCreated:
        """Create a workspace that you own.

        Args:
            name: The name, 1 to 32 letters, digits, spaces, hyphens or
                underscores.

        Returns:
            The new workspace's ``id`` and ``name``.

        Raises:
            SquareCloudAPIError: 403 ``UPGRADE_REQUIRED`` on plans other
                than Standard, Pro and Enterprise. 400
                ``WORKSPACE_LIMIT_REACHED`` when you already own as many
                workspaces as your plan allows.
        """
        return self._c._r('POST', '/workspaces', json_body={'name': name})

    def list(self) -> builtins.list[t.Workspace]:
        """Return every workspace you own or belong to.

        Each workspace comes with its members and shared applications and
        databases.
        """
        return self._c._r('GET', '/workspaces')

    def get(self, workspace_id: str) -> t.Workspace:
        """Return a workspace with its members and shared applications and databases.

        Only this call returns ``owner_features``, which tells what the
        owner's plan gives the members.

        Args:
            workspace_id: The id of a workspace you own or belong to.
        """
        return self._c._r('GET', f'/workspaces/{_q(workspace_id)}')

    def update(
        self,
        workspace_id: str,
        *,
        name: str | None = None,
        icon: t.WorkspaceIcon | Literal[_Unset.UNSET] | None = _UNSET,
    ) -> t.WorkspaceUpdated:
        """Rename a workspace you own or change its icon.

        Pass at least one of ``name`` and ``icon``. The call allows one
        change every 10 seconds.

        Args:
            workspace_id: The workspace id.
            name: The new name, 1 to 32 characters.
            icon: The new icon, such as ``{'name': 'rocket', 'color':
                'teal'}``. Pass ``None`` to remove the icon, or leave it out
                to keep the current one.

        Returns:
            The workspace's ``id``, ``name`` and ``icon``.

        Raises:
            SquareCloudAPIError: 400 ``INVALID_NAME`` or ``INVALID_ICON``
                for a value the API does not accept, and ``INVALID_INPUT``
                when neither is given. 404 ``WORKSPACE_NOT_FOUND`` when you
                do not own the workspace.
        """
        body: dict[str, Any] = {'workspaceId': workspace_id}
        if name is not None:
            body['name'] = name
        if icon is not _UNSET:
            body['icon'] = icon
        return self._c._r('PATCH', '/workspaces', json_body=body)

    def delete(self, workspace_id: str) -> None:
        """Delete a workspace.

        Only the workspace owner can delete it.

        Args:
            workspace_id: The workspace id.
        """
        self._c._request(
            'DELETE', '/workspaces', json_body={'workspaceId': workspace_id}
        )

    def leave(self, workspace_id: str) -> None:
        """Leave a workspace you belong to.

        The owner cannot leave. Delete the workspace instead.

        Args:
            workspace_id: The workspace id.
        """
        self._c._request(
            'DELETE', '/workspaces/leave', json_body={'workspaceId': workspace_id}
        )


class AsyncWorkspaces(_AsyncGroup):
    """The async version of :class:`Workspaces`, reached as ``client.workspaces``.

    Every method takes the same arguments as in :class:`Workspaces` and
    returns a coroutine.
    """

    def __init__(self, sync: Workspaces) -> None:
        super().__init__(sync)
        self.members = AsyncMembers(sync.members)
        self.apps = AsyncWorkspaceApps(sync.apps)
        self.databases = AsyncWorkspaceDatabases(sync.databases)

    create = _aio(Workspaces.create)
    list = _aio(Workspaces.list)
    get = _aio(Workspaces.get)
    update = _aio(Workspaces.update)
    delete = _aio(Workspaces.delete)
    leave = _aio(Workspaces.leave)


class Members(_Group):
    """Add, update and remove the members of a workspace.

    Reach it as ``client.workspaces.members``. A member's ``group`` is their
    role. ``'admin'`` can manage everything, including snapshot restores.
    ``'maintain'`` is the developer role, with commits, files, DNS, the
    cache, environment variables, and creating and listing snapshots.
    ``'manager'`` can monitor and start or stop applications and databases,
    and ``'view'`` can only read.

    An API key that adds a member or changes a role needs the scopes that
    the role grants, such as ``envs:*`` and ``snapshots:*`` for
    ``'maintain'``, and the database scopes when the workspace has
    databases. Otherwise the call fails with 403 ``SCOPE_NOT_GRANTABLE``.
    A deadline (``expires_at``) is a date such as ``'2026-12-31'``, which
    means midnight UTC, or a date and time with its zone, in the future and
    at most 365 days ahead. A ``datetime`` is sent in UTC. When it passes,
    the member loses access.
    """

    def add(
        self,
        workspace_id: str,
        code: str,
        group: t.WorkspaceGroup,
        *,
        expires_at: Time | None = None,
    ) -> None:
        """Add a user to the workspace with the invite code they gave you.

        Args:
            workspace_id: The workspace id.
            code: The invite code the user got from :meth:`invite_code`.
            group: The member's role.
            expires_at: When the member's access ends. By default it does
                not end.

        Raises:
            SquareCloudAPIError: 400 ``INVALID_EXPIRES_AT`` for a deadline
                in the past or more than 365 days ahead.
        """
        body = {'workspaceId': workspace_id, 'code': code, 'group': group}
        if expires_at is not None:
            body['expires_at'] = _iso(expires_at)
        self._c._request('POST', '/workspaces/members', json_body=body)

    def update(
        self,
        workspace_id: str,
        member_id: str,
        group: t.WorkspaceGroup | None = None,
        *,
        expires_at: Time | Literal[_Unset.UNSET] | None = _UNSET,
        alerts: bool | None = None,
    ) -> None:
        """Change a member's role, access deadline or alerts.

        Pass at least one of ``group``, ``expires_at`` and ``alerts``. What
        you leave out stays as it is. A member can call this on their own
        row only to turn their alerts off.

        Args:
            workspace_id: The workspace id.
            member_id: The member's user id.
            group: The new role.
            expires_at: When the member's access ends. Pass ``None`` to
                remove the deadline.
            alerts: Whether the member gets the workspace alerts.

        Raises:
            SquareCloudAPIError: 400 ``INVALID_EXPIRES_AT`` for a deadline
                in the past or more than 365 days ahead. 404
                ``MEMBER_NOT_FOUND`` when the user is not a member.
        """
        body: dict[str, Any] = {'workspaceId': workspace_id, 'memberId': member_id}
        if group is not None:
            body['group'] = group
        if expires_at is not _UNSET:
            body['expires_at'] = None if expires_at is None else _iso(expires_at)
        if alerts is not None:
            body['alerts'] = alerts
        self._c._request('PATCH', '/workspaces/members', json_body=body)

    def remove(self, workspace_id: str, member_id: str) -> None:
        """Remove a member from the workspace.

        Only the workspace owner can do this.

        Args:
            workspace_id: The workspace id.
            member_id: The member's user id.
        """
        self._c._request(
            'DELETE',
            '/workspaces/members',
            json_body={'workspaceId': workspace_id, 'memberId': member_id},
        )

    def invite_code(self) -> str:
        """Return an invite code for your own account.

        Give it to a workspace owner, who adds you with :meth:`add`. The
        code expires after 5 minutes, and you can get a new one every 5
        minutes.
        """
        return str(
            (self._c._r('GET', '/workspaces/members/code') or {}).get('code') or ''
        )


class AsyncMembers(_AsyncGroup):
    """The async version of :class:`Members`."""

    add = _aio(Members.add)
    update = _aio(Members.update)
    remove = _aio(Members.remove)
    invite_code = _aio(Members.invite_code)


class WorkspaceApps(_Group):
    """Share your applications with a workspace.

    Reach it as ``client.workspaces.apps``.
    """

    def add(self, workspace_id: str, app_id: str | Iterable[str]) -> None:
        """Share one or more of your applications with a workspace you own.

        Members then reach each one with the composite id
        ``'<appId>-<workspaceId>'``.

        Args:
            workspace_id: The workspace id.
            app_id: The id of an application you own, or an iterable of 1 to
                20 ids. A list is shared all or nothing.

        Raises:
            SquareCloudAPIError: 400 ``INVALID_APP_IDS`` for an empty list,
                a list of more than 20 ids, or a composite id.
        """
        body = _ids({'workspaceId': workspace_id}, 'app', app_id)
        self._c._request('POST', '/workspaces/applications', json_body=body)

    def remove(self, workspace_id: str, app_id: str) -> None:
        """Stop sharing an application with the workspace.

        Only the workspace owner can do this.

        Args:
            workspace_id: The workspace id.
            app_id: The id of the shared application.
        """
        self._c._request(
            'DELETE',
            '/workspaces/applications',
            json_body={'workspaceId': workspace_id, 'appId': app_id},
        )


class AsyncWorkspaceApps(_AsyncGroup):
    """The async version of :class:`WorkspaceApps`."""

    add = _aio(WorkspaceApps.add)
    remove = _aio(WorkspaceApps.remove)


class WorkspaceDatabases(_Group):
    """Share your databases with a workspace.

    Reach it as ``client.workspaces.databases``. Members reach a shared
    database through ``client.databases`` with the composite id
    ``'<databaseId>-<workspaceId>'``, and what they can do depends on their
    role. Any member can read it, but the view and manager roles do not see
    its ``port``. Managers can also start and stop it, maintainers can read
    its certificate and take snapshots, and admins can reset its credentials
    and restore it. Only you can update or delete it.
    """

    def add(self, workspace_id: str, database_id: str | Iterable[str]) -> None:
        """Share one or more of your databases with a workspace you own.

        Args:
            workspace_id: The workspace id.
            database_id: The id of a database you own, or an iterable of 1
                to 20 ids. A list is shared all or nothing.

        Raises:
            SquareCloudAPIError: 400 ``INVALID_DATABASE_IDS`` for an empty
                list or a list of more than 20 ids,
                ``DATABASE_ALREADY_IN_WORKSPACE`` when every database is
                already shared, and ``DATABASES_LIMIT_REACHED`` when the
                workspace already has 100. 403 ``SCOPE_NOT_GRANTABLE`` when
                your API key lacks the database scopes that the members
                would gain.
        """
        body = _ids({'workspaceId': workspace_id}, 'database', database_id)
        self._c._request('POST', '/workspaces/databases', json_body=body)

    def remove(self, workspace_id: str, database_id: str) -> None:
        """Stop sharing a database with the workspace.

        Only the workspace owner can do this.

        Args:
            workspace_id: The workspace id.
            database_id: The id of the shared database.

        Raises:
            SquareCloudAPIError: 400 ``DATABASE_NOT_FOUND`` when the
                database is not in the workspace.
        """
        self._c._request(
            'DELETE',
            '/workspaces/databases',
            json_body={'workspaceId': workspace_id, 'databaseId': database_id},
        )


class AsyncWorkspaceDatabases(_AsyncGroup):
    """The async version of :class:`WorkspaceDatabases`."""

    add = _aio(WorkspaceDatabases.add)
    remove = _aio(WorkspaceDatabases.remove)
