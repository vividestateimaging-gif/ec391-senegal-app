Design preview deployed by Cayden (Nov 29, 15:23) from .worktrees/design-deploy, a plain copy of the design branch with no .git:
https://ec391-senegal-p6f3ss535-app-project12.vercel.app
(Vercel Deployment Protection is on, so it opens only for the account owner while logged into Vercel.)
D-BUILD's preview step is done. Mark D-BUILD done. D-MERGE still waits for Cayden's "approve design" or a list of changes.
Cause of the earlier "fetch failed": the Mac's hostname had a control character in it (`cX\u0005), which Node refuses to send in a request header. Cayden reset it with scutil, and Vercel works again. .worktrees/design-deploy can be deleted later.
