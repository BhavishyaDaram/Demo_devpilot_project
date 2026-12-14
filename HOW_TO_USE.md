# devpilot-demo - a tiny repo with a deliberate bug, for your first DevPilot run

1. On github.com: **+ > New repository**, name it `devpilot-demo`.
   Leave "Add a README", ".gitignore" and "license" **unchecked** (the repository must be empty). Click Create.
2. In Terminal, in this folder, push the files (replace YOUR-NAME):

       chmod +x push.sh
       ./push.sh https://github.com/YOUR-NAME/devpilot-demo.git

   (If GitHub asks for a password, use your GitHub login via the browser prompt or a personal access token; this is
   your normal git push, unrelated to DevPilot's token.)
3. On the repository's **Issues** tab create a new issue with the title and body from `ISSUE.md`. It must be **#1**.
4. Create the DevPilot token limited to this one repository (guide, Chapter 6.2), put it in `.env`, restart the backend.
5. In DevPilot: Repositories > Connect (YOUR-NAME / devpilot-demo) > Indexing > Index > New task > issue 1.

The bug: `validate_email('@example.com')` returns True. The existing tests pass, so only the issue reveals the bug.
Expected fix: require exactly one `@`, text before it, and a dot-containing domain after it, plus a new unit test.
