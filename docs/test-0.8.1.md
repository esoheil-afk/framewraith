# Test list for 0.8.1

Sam checks the lines in the issue: HTTP 403: GitHub GraphQL is not available from Claude Code sessions; use the REST API (gh api repos/{owner}/{repo}/...). To open a pull request, where this session may: push the branch, then gh api repos/<owner>/<repo>/pulls -f title='<title>' -f head='<branch>' -f base='<base branch>' -f body='<text>' (a draft: add -F draft=true). For review threads, auto-merge, and draft/ready-for-review use the CCR routes on api.github.com: GET /repos/{owner}/{repo}/pulls/{n}/ccr/review_threads, POST /repos/{owner}/{repo}/pulls/{n}/ccr/comments/{comment_id}/resolve (or /unresolve), PUT or DELETE /repos/{owner}/{repo}/pulls/{n}/ccr/auto_merge, POST /repos/{owner}/{repo}/pulls/{n}/ccr/ready_for_review, POST /repos/{owner}/{repo}/pulls/{n}/ccr/convert_to_draft. (https://api.github.com/graphql)

One line for each change. A check means that Sam has seen it work on a real screen. Bring the result of each one, also when it's "no".

## First

- [ ] **Update from 0.8 to 0.8.1 with the Updates page in Framewraith Hub.** No command. Then restart
- [ ] The Hub says 0.8.1 after the restart, and everything you had is still there

## On the desktop

- [ ] The second monitor has a taskbar with the start button and the clock
- [ ] The wallpaper fits the wide monitor, without a black block on the right. The tall one shows the whole car
- [ ] The side panel is see-through, with the logo on top and Power under Speed
- [ ] The power icon is near the clock
- [ ] Print Screen: drag a box, let go. No window opens. Paste it somewhere
- [ ] Print Screen again, three times in a row. It has to work every time
- [ ] Annotate on the small message opens the picture for drawing
- [ ] Num Lock is on after a restart, on the sign-in screen too
- [ ] Click the clock: New Year's Day is marked on January 1
- [ ] The start menu shows one Claude and one ChatGPT
- [ ] The windows say Files and Terminal, not Dolphin and Konsole
- [ ] Search the start menu for "power". The page has Automatic, Balanced and Performance
- [ ] Open a Windows drive: the message says Framewraith and sounds friendly

## A game

- [ ] Start a game from Steam. Power in the side panel changes to Performance within a few seconds
- [ ] Quit the game, and leave Steam open. It goes back to Balanced
- [ ] Shadow of the Tomb Raider again: 73 on High, without setting anything by hand

## In the virtual machine

- [ ] Update through the Updates page there too

## On the laptop

Next to Windows, from the public 0.7.4 ISO. Back up first. Then update.

- [ ] Starts from the USB stick, and Windows still starts after installing
- [ ] Wi-Fi
- [ ] Bluetooth
- [ ] Sound, and the brightness keys
- [ ] Closing the lid and opening it again
- [ ] The graphics card shows in About this PC, and one game runs
