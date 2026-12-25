# The usual tests

Every version gets these, next to whatever is new in it. GitHub copies the part below the line into a test sheet for each test ISO, together with the finished lines from the [checklist](next-build.md).

**How to test:** one line at a time, the way a person would do it. Say what you see, not what should be there. A line passes only when someone saw it work. When something is odd, a picture of the screen helps more than a description.

<!-- sheet -->
## Every version

Install:

- [ ] The ISO starts, and its version matches the file name
- [ ] The installer shows which disk it will use before anything is erased
- [ ] The time left stays believable. Write down the total: ______
- [ ] It restarts into the installed system by itself. Seconds of black screen: ______

First start:

- [ ] Signing in works, and the clock is right
- [ ] The desktop, the wallpaper and the side panel look right
- [ ] The Welcome window fits the screen, with its bottom row visible
- [ ] Nothing says Bazzite, except in the credits

Daily use:

- [ ] A website opens in Firefox
- [ ] An app installs from its card, opens, and can be uninstalled
- [ ] Update everything finishes without an error
- [ ] Privacy mode turns on, the shield shows, and it turns off again
- [ ] Lockdown locks the screen, and the internet comes back after
- [ ] "How protected am I?" matches what's really set
- [ ] Restart, shut down, and sleep and wake up

Updating:

- [ ] The version before updates to this one. The wallpaper and files are still there
- [ ] Go back returns to it, and it stays there

## On a real PC, before a final version

- [ ] Sound, Wi-Fi, Bluetooth, a second screen
- [ ] A full screen video plays smoothly, on YouTube and in VLC
- [ ] Heat and fan noise at rest and in a game
- [ ] A Steam game plays for an hour. Frame rate: ______
- [ ] Windows still starts, from its own drive
- [ ] With Secure Boot on
- [ ] With an AMD card, and with an Nvidia card
