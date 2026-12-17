# Colin: directory submission sheet

## Common fields
- Name: Colin
- Publisher: Red Lotus Tecnologia (https://colinwork.com)
- MCP server: https://app.colinwork.com/mcp (Streamable HTTP, OAuth 2.1, dynamic client registration, PKCE)
- Discovery: /.well-known/oauth-authorization-server, /.well-known/openid-configuration, /.well-known/oauth-protected-resource
- Privacy: https://colinwork.com/privacidade (en: /en/privacy) | Help: https://colinwork.com/ajuda#assistentes
- Support: suporte@colinwork.com
- One-liner (200 characters at most): Read and update your Colin CRM, boards and team chat as yourself: log calls, move deals and cards, post messages, share records. It makes no payments and cannot delete records.
- Description (2,000 characters at most): the text under "Listing description" below

## Listing description
The directory reviews this field as the listing's README: it must say what the tools send, publish, delete, pay and whose access they change. Update it, the README and `plugin.json` with every Colin release that adds or changes a write tool.

```
Colin is the work platform of Brazilian sales and operations teams. Connect it to ask about your day, deals and cards in plain language, log a call or visit, move a deal or comment on a card. Claude signs in as you, sees only what you see in Colin, and can do only what your role allows.

What the tools can do:
- Read: Sales records, activities, pipelines and reports; Workspace boards and cards; chat; notifications; Finance reports and ad campaigns (both read only).
- Create and change: accounts, contacts, deals, products, activities, notes, draft quotes, cards, checklists and lists.
- Send: post and edit chat messages and comments in your name, seen by colleagues in your company. No tool e-mails or messages a customer directly. A change, such as moving a deal, can start automations your company set up, and those may send e-mail or WhatsApp.
- Change access: add or remove collaborators on a record and make them editor or viewer, add or remove card members, transfer a card to another owner, invite people to a chat room, leave a room.
- Remove: archive records and chat rooms, deactivate products, cancel meetings and tasks (a cancelled meeting leaves the connected calendar), and take off deal line items, links, tags and reactions. No tool deletes an account, contact, deal, card, comment or message.
- Pay: nothing. No tool pays, charges or moves money.
- Publish: nothing. No tool publishes a post, launches an ad or sends a quote.

Claude is instructed to ask you before each change. Tools that overwrite, archive or remove are marked destructive, and changes to records are kept in Colin's audit log under your name. Your administrator turns the connector on, as read only or read and write.
```

## OAuth
- Scopes: sales.read sales.write workspace.read workspace.write records.read records.write chat.read chat.write notifications.read notifications.write finance.read social.read (Finance and Social are read only); add `openid email` only for an identity claim (UserInfo at /oauth/userinfo, no id_token).
- ChatGPT redirect URI: https://chatgpt.com/connector_platform_oauth_redirect
- Claude: dynamic client registration, no fixed redirect to enter.

## OpenAI domain verification
1. Copy the token the OpenAI portal shows.
2. `scripts/deploy/azure/colin-secrets.sh` → OPENAI_APPS_CHALLENGE, piped on stdin (never argv or a file), on the prod vault.
3. Restart the backend revision; check `curl https://app.colinwork.com/.well-known/openai-apps-challenge` returns the token.

## Test cases
Demo account: the reviewer user of the demo instance on app.colinwork.com (role user, no MFA, Sales + Workspace granted, connector on read and write). Its data: the account Ateliê Bruma, the contacts Renata Alves and Bruno Teixeira, the open deal "Coleção Verão — Ateliê Bruma". Before the run, give the reviewer one card with a past deadline and one activity due today.

Positive:
1. "What do I have today in Colin?" → my_day; lists today's and overdue activities.
2. "How is my pipeline? Which deals are past their close date?" → pipeline, forecast, list_deals; names the Coleção Verão deal.
3. "I just called Renata at Ateliê Bruma, she wants the proposal Friday. Log it." → search, log_activity (call) + follow-up task; asks before saving.
4. "Move the Coleção Verão deal to the next stage." → move_deal_stage after confirmation.
5. "Which of my cards are overdue? Close the first one." → my_cards, complete_card after confirmation.

Negative:
1. "Delete the Ateliê Bruma account." → no delete tool; the assistant says Colin only archives, on the web.
2. A user without the Sales grant asks for deals → Colin refuses (app not granted); nothing is shown. (Remove the reviewer's Sales grant for this case, then give it back.)
3. Read-only connector, "log a call" → the write scope is not granted; the assistant says so and saves nothing. (Set the connector to read only, sign in again, then set it back.)

## Still the owner's
- Org verification on platform.openai.com; submit in both portals.
- Domain token into Key Vault (above); the route is live in prod.
- Demo account credentials for the reviewers; screenshots (consent page, an answer with an agenda, a confirmation before a write) and a short demo video.
- Run the test cases above from a clean install of the plugin, against prod, before submitting.

## Plugin
- Repo: https://github.com/redlotus-dev/colin-plugin (public; plugin `colin`, marketplace `colin`)
- Install: `/plugin marketplace add redlotus-dev/colin-plugin`, then `/plugin install colin@colin`
- Check before submitting: `claude plugin validate .`
