# Lessons from earlier projects (read before each work block)

From Family Shopper (`doc/tasks/lessons.md`) and FieldProof (handover, demo runbook). Only the ones that matter today.

## GitHub and team
- Confirm the repo owner and the working folder before writing or cloning anything.
- Ask for teammates' GitHub usernames. Say clearly who gets invited and by which step.
- Setup steps check the real end state (repo exists? remote set? pushed?). Do not trust one combined command.
- Before every push: `git fetch`, merge `origin/main`, run `git status` and `git log origin/main..HEAD`. Say what goes up.
- Join gate commands with `&&`, never `;`. Never commit after a step that can fail. Check `git diff --cached --stat` is not empty.
- Public repo: no keys, no `.env`, no run logs with balances. Check before the first push.

## Demo
- Never run anything live on stage for the first time. One real end-to-end run is a gate before the demo.
- The real model behaves differently from the fake one. Test the demo inputs on the real model.
- Prepare a cached or recorded fallback for every slow or online step.
- Freeze the demo early. Laptop on power, sleep off, notifications off, `.env` hidden.
- Never start two model servers at once, or quantize while a server runs.

## Claims and pitch
- Every claim in the pitch or README must match a real test result. Say what is simulated in normal text size.
- Re-run the proof after the last edit, not before it.
- Check each formula or rule with real numbers before building it.
- Test what the app offers, not only what it accepts.

## Security
- Fail closed: if a check cannot run, the answer is "no", not "yes".
- Never trust a number or claim that comes from the client.
- Name side-effecting endpoints in every review, and keep them out of tests.
