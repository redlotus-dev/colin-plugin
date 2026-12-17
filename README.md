# Colin for Claude

Colin is a platform for Brazilian companies: Colin Sales (a B2B and B2C CRM) and Colin Workspace (Kanban boards for how a team works), with chat, notifications and shared records for accounts, contacts and products. Claude can also read Colin Finance reports and Colin Social's ad campaigns.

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

## Before you start

- Your company's Colin administrator turns the assistant connector on, under **Admin → Assistant connector**, as Read only or Read and write.
- You need a grant for each Colin app you want Claude to reach: Sales, Workspace, Finance or Social. Claude sees only what you see in Colin.

## Signing in

The first time Claude calls Colin, a browser opens Colin's own sign-in page. Sign in with your e-mail and password, or with Google or Microsoft, then choose what Claude may read and change. You can end the session at any time in Colin under **Connected devices**, in your account menu.

## What the server's tools can do

- **Read:** Sales records, activities, pipelines and reports; Workspace boards and cards; chat; notifications; Finance reports and ad campaigns (both read only).
- **Create and change:** accounts, contacts, deals, products, activities, notes, draft quotes, cards, checklists and lists.
- **Send:** post and edit chat messages and comments in your name, seen by colleagues in your company. No tool e-mails or messages a customer directly. A change, such as moving a deal, can start automations your company set up, and those may send e-mail or WhatsApp.
- **Change access:** add or remove collaborators on a record and make them editor or viewer, add or remove card members, transfer a card to another owner, invite people to a chat room, leave a room.
- **Remove:** archive records and chat rooms, deactivate products, cancel meetings and tasks (a cancelled meeting leaves the connected calendar), and take off deal line items, links, tags and reactions. No tool deletes an account, contact, deal, card, comment or message.
- **Pay:** nothing. No tool pays, charges or moves money.
- **Publish:** nothing. No tool publishes a post, launches an ad or sends a quote.

## How it acts

Every call is made as you, with your role, permissions and visibility. Claude is instructed to ask before each change. Tools that overwrite, archive or remove something are marked destructive, and changes to records are kept in Colin's audit log under your name. With the connector set to Read only, none of the tools that change something is offered.

## Support

[colinwork.com](https://colinwork.com) · suporte@colinwork.com

Privacy policy: https://colinwork.com/privacidade
