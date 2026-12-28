# How Framewraith gets made and checked

Framewraith is run by one person. A team would split this work over several people. Here is who, or what, does each part.

| Job in a team | Here |
|---|---|
| Product owner: what gets built, for whom, and what has to wait | Sam |
| Design: looks, words, what a Windows user expects | Sam decides. The drafts are made with AI tools |
| Developer | The code is written with an AI assistant from Sam's decisions, and he is responsible for it. See [Using AI](../CONTRIBUTING.md#using-ai) |
| Code checks | Automatic: [`tests/run.sh`](../tests/run.sh) before every build, CodeQL for security |
| Build engineer | Automatic: [Build image](../.github/workflows/build.yml) every week, [Build installer ISO](../.github/workflows/build-iso.yml) for each version |
| Tester, first pass | Automatic: every ISO is installed in a virtual machine, started, signed in to and checked, with pictures. Next to a second drive with a pretend Windows, which has to stay unchanged and still start |
| Tester, second pass | Sam, by hand, with a test sheet for each version. Results are in the [test log](test-log.md), good and bad |
| Watching what we depend on | Automatic: [Watch upstream](../.github/workflows/upstream.yml) every morning |
| Security watch | Automatic: [Check for known vulnerabilities](../.github/workflows/security.yml) every morning. It compares the public build with the lists from NIST, Fedora and CISA, writes the website's [Security page](https://framewraith.com/security) and keeps an issue (label `security-check`) with what's still open |
| Early warning for updates | Automatic: [a rehearsal](../.github/workflows/rehearsal.yml) every Sunday, two days before the real build |
| Project manager: status, dates, open work | Automatic: the [Tracker](https://github.com/esoheil-afk/framewraith/issues/1) |
| Release manager | Sam. Nothing is published without his yes |

## From an idea to a release

1. **Written down.** Every request goes in the [checklist](next-build.md) or the [roadmap](../ROADMAP.md), with why. A version that gets too big is split.
2. **Built once.** The build stops by itself when the checklist still has open lines, or when a version number was used before.
3. **Tested by a machine.** The ISO has to install, start, sign in and pass its checks.
4. **Tested by a person.** GitHub opens a test sheet: what's new, and the [usual list](test-plan.md).
5. **Approved.** Sam says yes or no.
6. **Written up.** Every build has a row in [the list of builds](builds.md), failed ones too, with what went wrong and what we learned.

## What has to be true before a version goes out

- The automatic test passed on that exact ISO.
- Every line on its test sheet is checked, or the open ones are named as known problems on the download page.
- Nothing on it can lose someone's files, or stop a PC from starting.
- An older version was updated to it, and going back worked.
- The version number is the same in the file name, on the screen, on GitHub and on the website.

A **final** version also needs a real PC, next to being tried in a virtual machine: AMD and Nvidia graphics, dual boot with Windows, a real game, and Secure Boot.

## What isn't covered yet

- **No final version so far.** Everything up to now is a beta, tested in VMware on one laptop. Real PCs come next.
- **The new parts of 0.5 went out before a person had tried them.** The test the next day found problems, listed in the test log. That's why there are test sheets now.
- **The weekly update isn't started and tested before PCs get it.** The build stops when something is missing, and the rehearsal gives two days of warning, but nobody checks that the result starts. That's next.
- **One person approves everything.** Someone with other hardware who tries a beta and [says what happened](https://github.com/esoheil-afk/framewraith/issues/new/choose) helps more than anything else.
