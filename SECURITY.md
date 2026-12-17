# Security and changes

Rota Wrapped holds no branch or volunteer data. The risk it carries is in its code: the dashboard pages receive Three Rings data from a logged-in session, so a harmful change to those pages could misuse that data. These rules control that risk.

## How the code is protected

- **The buttons check the pages they send data to.** Each button carries the SHA-256 fingerprint of the approved `dashboard.html` or `me.html`. Before sending any data it downloads the page, works out its fingerprint and compares. If the page has changed, or can't be checked, the button closes the tab, sends nothing and tells the user. Changing the code on GitHub therefore can't reach anyone whose button was made before the change.
- **The pages can't send data anywhere.** A content security policy on every page blocks connections to any other website, outside scripts, outside images and form submissions. The only thing the dashboard may fetch is the encrypted font from this site.
- **Each person sees only what Three Rings already lets them see.** The buttons use the person's own Three Rings login. There is no shared account, password or API key.

## Who can change the code

- Only the repository owner has write access. Two-factor authentication must be on for that account.
- Any connected app with write access (for example an AI coding assistant) is removed or limited to this repository when not in use.

## Making a change

1. Make the change on a branch, not directly on `main`.
2. A second person checks it. For a non-technical reviewer, the minimum is: read the change summary, and confirm with `git diff` that no new web address appears in the pages.
3. Test with a real Three Rings login.
4. Run `python3 tools/approve.py` to record the new fingerprints, then merge to `main`.
5. Send a fresh set-up link to the people who use the buttons, quoting the approved version shown on the install page. Old buttons stop working until people add the new ones.

## What this doesn't cover

Someone with write access could change `index.html` so that **new** set-up links make harmful buttons. Existing buttons are unaffected. That is why access to the repository is restricted and protected by two-factor authentication, and why set-up links are only sent by the rota manager after an approved change.

Report concerns to the branch rota manager.
