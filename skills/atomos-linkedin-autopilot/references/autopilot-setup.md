# Autopilot setup

One-time setup, about 20 minutes. After it, a post file with `approved: yes` goes out by itself at its `publish_at` time.

The steps on LinkedIn's side follow LinkedIn's developer documentation as read on 25 December 2026. Menu names in the Developer Portal can change; go by the product and permission names.

## Contents

1. What you need
2. Create the LinkedIn app
3. Create the access token
4. Create the private repository
5. Dry run, then go live
6. Every 60 days: renew the token
7. If something goes wrong

## 1. What you need

- A LinkedIn account, and a LinkedIn company page to attach the app to. LinkedIn asks for a page when you create an app.
- A GitHub account. A private repository and the scheduled runs used here fit in GitHub's free allowance.

## 2. Create the LinkedIn app

1. Open https://www.linkedin.com/developers/apps and create an app. Give it your own name and attach your company page.
2. On the app's **Products** tab, add **Share on LinkedIn** (this grants the permission `w_member_social`, which lets the app create posts for you) and **Sign In with LinkedIn using OpenID Connect** (permissions `openid` and `profile`, used once per run to read your member id).

Both products are open to every developer; neither needs LinkedIn's approval.

## 3. Create the access token

1. Open LinkedIn's token generator: https://www.linkedin.com/developers/tools/oauth/token-generator
2. Choose your app, tick `openid`, `profile` and `w_member_social`, and approve the request as yourself.
3. Copy the token. Note the expiry date shown on the page.

The token lets its holder post as you. Treat it like a password: never paste it into a chat with an assistant, a file in the repository, or an issue. It goes in one place only, the repository secret in the next step.

## 4. Create the private repository

1. Create a new **private** repository on GitHub, for example `linkedin-queue`.
2. Add these files from the skill:

   ```
   .github/workflows/linkedin-autopilot.yml   <- assets/linkedin-autopilot.yml
   autopilot/publish.py                       <- scripts/publish.py
   autopilot/check_draft.py                   <- scripts/check_draft.py
   autopilot/tells.json                       <- scripts/tells.json
   queue/                                     <- your post files go here
   ```

3. In the repository, open **Settings > Secrets and variables > Actions**.
   - Under **Secrets**, add `LINKEDIN_ACCESS_TOKEN` with the token.
   - Under **Variables**, add `LINKEDIN_TOKEN_EXPIRES` with the expiry date, written like `2027-03-01`. The run warns you in its log during the last seven days.

## 5. Dry run, then go live

1. Add one queue file with `approved: yes` and a `publish_at` a few minutes in the past.
2. Open the **Actions** tab, choose **LinkedIn autopilot**, and press **Run workflow** with "Really post?" set to **no**. The log should say `would post  <file>`.
3. Run it again with **yes**. The log says `posted`, the post appears on your profile, and the file gains a `published:` line.

From then on the schedule runs twice an hour. GitHub can start a scheduled run several minutes late, so treat `publish_at` as "not before", not as an exact minute.

## 6. Every 60 days: renew the token

LinkedIn issues access tokens that last 60 days, and renewing them automatically is open only to LinkedIn's approved partners. So every two months: repeat step 3, then update the secret and the expiry variable. If you forget, nothing is lost: posts stay in the queue, the run fails with "the token may have expired", and files more than 24 hours late wait for a new `publish_at`.

## 7. If something goes wrong

| The log says | What it means | What to do |
| --- | --- | --- |
| `skip ... not approved` | The file has no `approved: yes` | Read the post, then set it |
| `skip ... draft checker rates it heavy` | The text is full of stock AI phrasing | Rewrite it with the humanizer skill |
| `skip ... hours late` | The run was down when it was due | Set a new `publish_at` |
| `wait ... daily limit` | One post a day by default | It goes out the next day, or raise `--max-per-day` in the workflow |
| `FAILED ... HTTP 401` | Token expired or revoked | Step 6 |
| `FAILED ... HTTP 403` | The token lacks `w_member_social` | Add the product in step 2 and create a new token |
| `FAILED ... HTTP 422` or `400` | LinkedIn refused the text | Read the message; a duplicate of a recent post is a common cause |

To stop everything at once: Actions tab > LinkedIn autopilot > "..." > Disable workflow. To cut the app off from your account: LinkedIn > Settings > Data privacy > Permitted services.
