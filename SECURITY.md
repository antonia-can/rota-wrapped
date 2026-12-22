# Security and changes

Our Rota Roundup holds no branch or volunteer data. The risk it carries is in its code: the dashboard pages receive Three Rings data from a logged-in session, so a harmful change to those pages could misuse that data. These rules control that risk.

## How the code is protected

- **The pages can't send data anywhere.** A content security policy on every page blocks connections to any other website, outside scripts, outside images and form submissions. The only thing the dashboard may fetch is the encrypted font from this site. This guards against flaws and accidental leaks. It does not stop someone with write access to this repository, because they could remove it.
- **Each person sees only what Three Rings already lets them see.** The buttons use the person's own Three Rings login. There is no shared account, password or API key.

A check that made the buttons verify the dashboard page before sending data was tried in December 2026. Three Rings' own security policy stops its pages connecting to other websites, so the check could not run and was removed.

## Who can change the code

- Only the repository owner has write access. Two-factor authentication must be on for that account.
- Any connected app with write access (for example an AI coding assistant) is removed or limited to this repository when not in use.

## Making a change

1. Make the change on a branch, not directly on `main`.
2. A second person checks it. For a non-technical reviewer, the minimum is: read the change summary, and confirm that no new web address appears in the pages and the content security policy line is unchanged.
3. Test with a real Three Rings login, then merge to `main`.

Report concerns to the branch rota manager.
