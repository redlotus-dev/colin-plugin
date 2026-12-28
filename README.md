# Colin for Claude

Colin is a platform for Brazilian companies: Colin Sales (a B2B and B2C CRM) and Colin Workspace (Kanban boards for how a team works), with chat, notifications and shared records for accounts, contacts and products. Claude can also read Colin Finance reports, and read and manage Colin Social's client brands and ad campaigns.

This plugin connects Claude to your Colin instance at `https://app.colinwork.com/mcp` and adds four skills:

| Skill | What it does |
|---|---|
| `plan-my-day` | Reads your activities for today and your overdue and upcoming cards, and orders them. |
| `review-my-pipeline` | Looks at your open deals and points out the stuck, late and unprotected ones. |
| `log-a-call-or-visit` | Turns your notes on a call or visit into the activity, the next step and any deal change. |
| `triage-my-cards` | Goes through your Workspace cards and proposes what to close, move or chase. |

## Install

In Claude Code:

```
/plugin marketplace add redlotus-dev/colin-plugin
/plugin install colin@colin
```

In Claude (web, desktop): add Colin from the connector directory, or add the custom connector `https://app.colinwork.com/mcp`.

In ChatGPT: add Colin from the plugin directory once it is listed. The same server, sign-in and tools apply; the package for OpenAI is the root `plugin.json` and `mcp.json` (see `docs/submission.md`).

## Before you start

- Your company's Colin administrator turns the assistant connector on, under **Admin → Assistant connector**, as Read only or Read and write.
- You need a grant for each Colin app you want Claude to reach: Sales, Workspace, Finance or Social. Claude sees only what you see in Colin.

## Signing in

The first time Claude calls Colin, a browser opens Colin's own sign-in page. Sign in with your e-mail and password, or with Google or Microsoft, then choose what Claude may read and change. You can end the session at any time in Colin under **Connected devices**, in your account menu.

## What the server's tools can do

- **Read:** Sales, Workspace, chat, notifications, Finance reports, client brands and ad campaigns.
- **Create and change:** accounts, contacts, deals, products, activities, draft quotes and revisions that supersede a sent quote, cards, files and documents on cards. With the permission, also setup: fields, tags, boards, pipelines, lost reasons, lifecycle stages, deal forms, territories, web forms, automations, Triggers.
- **Send:** chat messages and comments to colleagues. Review rounds, invites, reminders and replies are e-mailed to outside reviewers you name. An automation or Trigger you turn on, or one a change sets off, may e-mail or WhatsApp customers or other addresses.
- **Publish:** create an ad campaign, paused, at your ad networks; send changes to existing campaigns, live ones included; pause or resume them; turn web forms on or off. First launch is done in Colin. No tool publishes social posts or sends quotes.
- **Pay:** no tool pays or moves money. Resuming a paused campaign makes it spend again, within the ceilings set in Colin.
- **Change access:** record collaborators, card members and owner, chat room members, outside reviewers of a review, and client contacts who get approvals and reports. Users and roles stay in Colin.
- **Remove:** archive records, rooms, fields, forms, lifecycle stages, pipelines, territories and brands; deactivate lost reasons; cancel meetings and tasks; take off deal line items, form fields, links, tags and reactions. No tool deletes a record, card, comment, message or file.
- **YouTube:** excluded. No tool reads it or acts on it.

## How it acts

Every call is made as you, with your role, permissions and visibility. Claude is instructed to ask before each change. Tools that overwrite, archive or remove something are marked destructive, and changes to records are kept in Colin's audit log under your name. With the connector set to Read only, none of the tools that change something is offered.

## Support

[colinwork.com](https://colinwork.com) · suporte@colinwork.com

Privacy policy: https://colinwork.com/privacidade
