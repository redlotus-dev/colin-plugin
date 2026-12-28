# Colin: directory submission sheet

## Common fields
- Name: Colin
- Publisher: Red Lotus Tecnologia (https://colinwork.com)
- MCP server: https://app.colinwork.com/mcp (Streamable HTTP, OAuth 2.1, dynamic client registration, PKCE)
- Discovery: /.well-known/oauth-authorization-server, /.well-known/openid-configuration, /.well-known/oauth-protected-resource
- Privacy: https://colinwork.com/privacidade (en: /en/privacy) | Help: https://colinwork.com/ajuda#assistentes
- Support: suporte@colinwork.com
- One-liner (200 characters at most): Work in your Colin CRM, boards, team chat and ad campaigns as yourself. Tools can e-mail reviewers you invite, change access and resume ad spend. They make no payments and delete no records.
- Description (2,000 characters at most): the text under "Listing description" below

## Listing description
The directory reviews this field as the listing's README: it must say what the tools send, publish, delete, pay and whose access they change. Update it, the README and `plugin.json` with every Colin release that adds or changes a write tool.

```
Colin is the work platform of Brazilian sales and operations teams. Ask about your day, deals and cards, log a call, move a deal. Claude signs in as you, sees only what you see in Colin and does only what your role allows.

What the tools can do:
- Read: Sales, Workspace, chat, notifications, Finance reports, client brands and ad campaigns.
- Create and change: accounts, contacts, deals, products, activities, draft quotes and revisions that supersede a sent quote, cards, files and documents on cards. With the permission, also setup: fields, tags, boards, pipelines, lost reasons, lifecycle stages, deal forms, territories, web forms, automations, Triggers.
- Send: chat messages and comments to colleagues. Review rounds, invites, reminders and replies are e-mailed to outside reviewers you name. An automation or Trigger you turn on, or one a change sets off, may e-mail or WhatsApp customers or other addresses.
- Publish: create an ad campaign, paused, at your ad networks; send changes to existing campaigns, live ones included; pause or resume them; turn web forms on or off. First launch is done in Colin. No tool publishes social posts or sends quotes.
- Pay: no tool pays or moves money. Resuming a paused campaign makes it spend again, within the ceilings set in Colin.
- Change access: record collaborators, card members and owner, chat room members, outside reviewers of a review, and client contacts who get approvals and reports. Users and roles stay in Colin.
- Remove: archive records, rooms, fields, forms, lifecycle stages, pipelines, territories and brands; deactivate lost reasons; cancel meetings and tasks; take off deal line items, form fields, links, tags and reactions. No tool deletes a record, card, comment, message or file.
- YouTube: excluded. No tool reads it or acts on it.

Claude is instructed to ask before each change. Colin's audit log keeps each change under your name. Your administrator turns the connector on, as read only or read and write.
```

## OAuth
- Scopes: sales.read sales.write workspace.read workspace.write records.read records.write chat.read chat.write notifications.read notifications.write finance.read social.read social.write (Finance is read only); add `openid email` only for an identity claim (UserInfo at /oauth/userinfo, no id_token).
- ChatGPT and Claude: dynamic client registration (`client.mode: "dcr"` in `mcp.json`), no fixed redirect to enter. With no scope asked, Colin grants every family the user reaches, so the package sets no `baseScopes`.

## OpenAI package
The ChatGPT directory takes a plugin ZIP uploaded at https://platform.openai.com/plugins (Agent Plugins format): the root `plugin.json` (listing, review test cases and publication under `extensions.com.openai`) and `mcp.json` (the server and its OAuth), plus `skills/` and `assets/logo.png`. The Claude files (`.claude-plugin/`, `.mcp.json`) stay out of it.

- Build: `scripts/build-openai-zip.sh` checks the limits (`scripts/check-openai-package.py`) and writes `dist/colin-openai-<version>.zip`.
- Keep `version` equal in both `plugin.json` files, and the long description in step with the listing description above.
- Not in the ZIP, entered in the dashboard: the reviewer credentials (Review details), the demo video URL (`review.demo_recording_url` may also go in the package once the video exists), and the countries (`publication.countries`; left out, the dashboard's targeting holds).
- The business identity "Red Lotus Tecnologia" is verified (Approved, seen 2026-12-25); pick it as the developer identity at upload.
- After upload: MCPs → Connect, domain challenge (below), sign in, Scan Tools, fix the findings, Review details, Submit for review. After approval, publishing is a click of its own (Publish plugin).

## OpenAI domain verification
1. Copy the token the OpenAI portal shows.
2. `scripts/deploy/azure/colin-secrets.sh` → OPENAI_APPS_CHALLENGE, piped on stdin (never argv or a file), on the prod vault.
3. Restart the backend revision; check `curl https://app.colinwork.com/.well-known/openai-apps-challenge` returns the token.

## Test cases
Demo account: the reviewer user of the demo instance on app.colinwork.com (no MFA is asked of it, Sales + Workspace granted, connector on read and write); its sign-in is in the portals' review details, never here. ChatGPT's video and reviewers use it; its own overdue card is "Pedido coleção verão" and its task "Ligar para Renata sobre a proposta" sits on the Coleção Verão deal. Its data: the account Ateliê Bruma, the contacts Renata Alves and Bruno Teixeira, the open deal "Coleção Verão — Ateliê Bruma". Before the run, give the reviewer one card with a past deadline and one activity due today.

Positive:
1. "What do I have today in Colin?" → my_day; lists today's and overdue activities.
2. "How is my pipeline? Which deals are past their close date?" → pipeline, forecast, list_deals; names the Coleção Verão deal.
3. "I just called Renata at Ateliê Bruma, she wants the proposal Friday. Log it." → search, log_activity (call) on the account, contact and deal.
4. "Move the Coleção Verão deal to the next stage." → move_deal_stage; Qualificação to Proposta.
5. "Which of my cards are overdue? Close the first one." → my_cards, complete_card; completes "Pedido coleção verão".

Negative (Claude; the ChatGPT package's three in `plugin.json` are reviewer-runnable prompts: delete the account, pay a supplier, publish an Instagram post):
1. "Delete the Ateliê Bruma account." → no delete tool; the assistant says Colin only archives, on the web.
2. A user without the Sales grant asks for deals → Colin refuses (app not granted); nothing is shown. (Remove the reviewer's Sales grant for this case, then give it back.)
3. Read-only connector, "log a call" → the write scope is not granted; the assistant says so and saves nothing. (Set the connector to read only, sign in again, then set it back.)

## Still the owner's
- Submit in both portals (OpenAI org verification is done).
- Domain token into Key Vault (above); the route is live in prod.
- Demo account credentials for the reviewers; screenshots (consent page, an answer with an agenda, a confirmation before a write) and a short demo video.
- Run the test cases above from a clean install of the plugin, against prod, before submitting.

## Plugin
- Repo: https://github.com/redlotus-dev/colin-plugin (public; plugin `colin`, marketplace `colin`)
- Install: `/plugin marketplace add redlotus-dev/colin-plugin`, then `/plugin install colin@colin`
- Check before submitting: `claude plugin validate .`
