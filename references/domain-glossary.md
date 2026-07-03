# Domain Glossary

Use this reference when requirements mention tenants, users, members, sub-admins, project trees, groups, projects, devices, permissions, private roots, or search visibility.

## Core Terms

| Term | Chinese | Requirement Meaning |
| --- | --- | --- |
| Tenant | 租户 | A logical workspace that contains users, project trees, groups, projects, devices, and permission relationships. |
| Main user | 主用户 | The owner or primary administrator of the tenant-level view. Do not assume the main user sees every member-private node by default. |
| Member user | 成员用户 | A user invited into a tenant. The member can have a personal/private perspective that differs from the main user's project tree. |
| Sub-admin | 子管理员 | A member granted management permissions. Invitation alone must not imply visible project or group content in the tenant main view. |
| Project tree | 项目树 | The hierarchical view of groups and projects under a tenant or user perspective. Always state whose view is being described. |
| Group | 分组 | A tree node that can contain child groups and/or projects. |
| Normal group | 普通分组 | A group with no private-root behavior. Deletion follows normal empty-group rules. |
| Private group | 私有分组 | A group associated with a specific member and special visibility behavior while the association remains active. |
| Private root node | 私有根节点 | The root private group created for a member, usually on first invitation or initialization. It may exist even when hidden from the main user's tree. |
| Private empty root | 私有空根节点 | A private root with no groups or projects under it. In the main user's tenant project tree it is usually hidden; in the member's own view it may still be visible. |
| Project | 项目 | A managed business object under a group. A project may contain devices and may carry user permissions. |
| Device | 设备 | An object associated with a project. When a project is deleted, devices may move to the unassigned device list if the business rule says so. |
| Unassigned device list | 待分配设备列表 | The destination for devices detached from deleted projects. |
| Permission relationship | 权限关系 | The authorization link between users and groups, projects, or project trees. Removing permission can affect visibility without deleting the object. |
| Visibility | 可见性 | Whether an object appears in a particular user's tree/list/search. Visibility is perspective-specific and not the same as existence. |

## Required Distinctions

Use these distinctions explicitly in final specs whenever the requirement touches trees, groups, permissions, or private nodes.

| Distinction | Rule |
| --- | --- |
| Existence vs visibility | A hidden node can still exist in storage. Do not describe hiding as deletion unless the user explicitly says delete. |
| Visibility vs permission | A user may lose visibility because permission is removed; the object may remain visible to other roles or in other perspectives. |
| Hiding vs deletion | Hiding removes the node from a view. Deletion removes the object according to deletion rules and cleanup side effects. |
| Private vs normal group | A private group has special behavior only while it remains associated with the member as a private node. After conversion to normal group, private behavior must not apply. |
| Permission restoration vs property restoration | Restoring permission to a converted normal group must not automatically restore private-group properties unless explicitly required. |
| Search vs tree visibility | Search should usually follow the same role, permission, and visibility rules as the tree/list view. If it differs, document the exception. |

## Reusable Modeling Guidance

- Always state the perspective: main user, member owner, other member, sub-admin, or authorized user.
- Treat invitation, permission grant, content creation, permission removal, deletion, and re-invitation as separate lifecycle events.
- For each lifecycle event, state whether the object is created, shown, hidden, converted, deleted, or unchanged.
- For private roots, document both main tenant project tree behavior and member personal project tree behavior.
- For deletion rules, state cleanup of user permissions, child objects, devices, and search index visibility when applicable.
