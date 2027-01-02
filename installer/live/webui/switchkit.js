// The screen people see while files are being copied: a real progress bar, a
// few slides and a details box. The installer's own page keeps running behind
// it and comes back for the result, good or bad.
(function () {
    "use strict";
    const NAME = "@DISTRO@";
    const VERSION = "@VERSION@";

    // What the person sees, and which of the installer's phases belong to it.
    // USUAL is how long each phase takes, from Sam's laptop and desktop and GitHub's
    // machine. The copy shows how fast this PC is. The apps are copied while the
    // system is set up, so their own step is only what's left of them.
    const STEPS = [
        { text: "Preparing your disk", phases: ["waiting"] },
        { text: "Copying " + NAME, phases: ["copy"] },
        { text: "Setting up startup and your account", phases: ["deploy", "setup"] },
        { text: "Copying the apps and finishing up", phases: ["apps", "finish"] },
    ];
    const USUAL = { waiting: 11, copy: 165, deploy: 55, setup: 7, apps: 14, finish: 36 };
    const LATER = 0.6;   // a PC that copies three times as slowly isn't three times as slow at the rest
    const SAVING = 40;   // after the last file, until everything is on the disk
    const ORDER = Object.keys(USUAL);
    const SLIDES = [
        ["Free, and it stays free", "No ads, no bloatware, no subscription. Your name and password stay on this PC."],
        ["Your Windows habits still work", "Start menu, taskbar, Ctrl+Shift+Esc for the task manager, Windows+Shift+S for a screenshot."],
        ["Changed or deleted the wrong file?", NAME + " can bring it back, even after you empty the Recycle Bin. It keeps earlier versions of your files for up to 30 days, and it's already on."],
        ["Games", "Steam is installed and runs many Windows games. Some online games block Linux, so check yours at areweanticheatyet.com."],
        ["Your apps", "Double-click \"Get your Windows apps\" on your desktop. Discord, Zoom, Spotify and more, one click each."],
        ["Lockdown", "Ctrl+Shift+F12 cuts the network, clears the clipboard and locks the screen. It never deletes your files."],
        ["Privacy you can switch on", "Encrypted site lookups and a different hardware address on each Wi-Fi network. A green shield near the clock shows it's on."],
        ["You can always go back", "Updates keep the version before. If one causes trouble, go back from the Updates page. Your files stay."],
        ["Back up your files", "Pika Backup copies them to a USB drive, by itself if you like. Install it from Your PC in @DISTRO@ Hub."],
        ["No Copilot. No AI unless you ask", NAME + " comes with no AI assistant. If you want one, you add it yourself."],
        ["Pick your look", "Windows 11, Windows 10 or Mac style, for gaming, work or a bit of both. Switch any time."],
        ["See your PC at work", "Command Center shows your processor, memory, disks and network on the desktop. One click turns it off."],
        ["Need help later?", "Open Help in the start menu and type a word like clock, printer or internet."],
        ["Virtual machines built in", "Run another system in a window, at close to full speed."],
        ["Linux is already around you", "Android phones, the Steam Deck and all 500 of the world's fastest supercomputers run on Linux."],
        ["Where the name comes from", "A wraith is a ghost. " + NAME + " stays out of your way: quiet in the background, fast when you play."],
    ];

    let box = null, slide = -1, slideAt = 0, finished = false;
    let begun = 0, phase = null, phaseAt = 0, lastPercent = 0, shownMinutes = 0;
    let times = [], copied = "";
    const el = id => document.getElementById(id);
    const size = n => (n / 1e9).toFixed(1);
    // Seconds since the page opened. The clock itself can jump during an
    // install, when the time zone or the time from the internet arrives.
    const now = () => performance.now() / 1000;
    const clock = s => Math.floor(s / 60) + ":" + String(Math.floor(s % 60)).padStart(2, "0");
    const stepOf = name => STEPS.findIndex(step => step.phases.includes(name));

    function open() {
        box = document.createElement("div");
        box.id = "sk";
        box.innerHTML = '<div class="in"><div class="top"><img src="switchkit-logo.svg" alt=""><div><b id="sk-name"></b><span id="sk-version"></span></div></div>' +
            '<div class="slide"><h2 id="sk-h"></h2><p id="sk-p"></p></div>' +
            '<div id="sk-work"><div class="row"><strong id="sk-left"></strong><span id="sk-pct"></span></div>' +
            '<div class="bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" id="sk-bar"><i id="sk-fill"></i></div>' +
            '<div class="note" id="sk-step"></div></div>' +
            '<div id="sk-done" hidden><button class="main" id="sk-restart">Restart now</button><button id="sk-stay">Not yet</button></div>' +
            '<div id="sk-key" hidden><b>A blue screen may come up once. It\'s for Secure Boot, and it waits only a few seconds.</b>' +
            '<ol><li>Press any key, then pick <b>Enroll MOK</b>. Don\'t pick Continue boot: that skips it.</li>' +
            '<li>"View key 0" is normal. Go down to <b>Continue</b>, then pick <b>Yes</b></li><li>Type <b>universalblue</b> and press Enter. Nothing shows while you type</li>' +
            '<li>Pick <b>Reboot</b></li></ol></div>' +
            '<button id="sk-more" aria-expanded="false" aria-controls="sk-list">Show details</button><ol id="sk-list" hidden></ol></div>';
        document.body.appendChild(box);
        el("sk-name").textContent = "Installing " + NAME;
        el("sk-version").textContent = VERSION;
        el("sk-more").addEventListener("click", () => {
            const list = el("sk-list");
            list.hidden = !list.hidden;
            el("sk-more").textContent = list.hidden ? "Show details" : "Hide details";
            el("sk-more").setAttribute("aria-expanded", String(!list.hidden));
        });
        for (const step of STEPS) {
            const row = document.createElement("li");
            row.innerHTML = '<i aria-hidden="true"></i><span></span><em></em><small></small>';
            row.querySelector("span").textContent = step.text;
            el("sk-list").appendChild(row);
        }
    }

    function close() {
        if (box) box.remove();
        box = null;
    }

    // Seconds left for the whole install, or null when it's too early to say.
    // After the last file, the PC still saves everything to the disk for a while.
    // The amount stands still then, and that must not count as a slow copy: 0.5
    // said "87 minutes left" two minutes before the end.
    function estimator(now) {
        let phase = null, phaseAt = 0, fullAt = 0, slower = 1, samples = [];
        return function (data) {
            if (data.phase !== phase) {
                phase = data.phase;
                phaseAt = now();
                fullAt = 0;
                samples = [];
            }
            const here = now() - phaseAt, copying = data.total > 0;
            let rate = 0;
            if (copying && data.done < data.total) {
                samples.push([now(), data.done]);
                while (samples.length > 2 && now() - samples[0][0] > 90) samples.shift();
            } else if (copying && !fullAt) {
                fullAt = now();
            }
            if (samples.length > 1) {
                const [first, last] = [samples[0], samples[samples.length - 1]];
                if (last[0] - first[0] >= 8) rate = (last[1] - first[1]) / (last[0] - first[0]);
            }
            if (phase === "waiting") return { rest: null, rate };
            if (phase === "copy" && rate > 0 && !fullAt) {
                // Every copy starts slowly, so begin with the usual time and trust this
                // PC's own speed more as more is copied. 0.6 said 13 minutes with 6 to go.
                const share = data.done / data.total;
                const seen = Math.max(0.3, here / share / USUAL.copy);
                // The further it is from usual, the sooner it counts.
                slower = 1 + (seen - 1) * share ** Math.max(0.6, 2.4 - 0.6 * seen);
            }
            if (phase === "copy" && (here < 35 || (data.done < 0.06 * data.total && here < 120))) return { rest: null, rate };
            const pace = slower, after = slower ** LATER;
            let rest;
            if (fullAt) rest = (phase === "copy" ? SAVING : 10) * pace - (now() - fullAt);
            else if (phase === "copy") rest = (USUAL.copy * (1 - data.done / data.total) + SAVING) * pace;
            else if (copying && rate > 0) rest = Math.min((data.total - data.done) / rate, 6 * USUAL[phase] * after);
            else rest = USUAL[phase] * after - here;
            // A step can always take a bit longer than expected.
            rest = Math.max(rest, 4);
            for (const later of ORDER.slice(ORDER.indexOf(phase) + 1)) rest += USUAL[later] * after;
            return { rest, rate };
        };
    }
    // One plain sentence per drive: what is erased, and what stays. "plan" has the
    // drives picked for the install, with the parts that get deleted or smaller.
    function driveWords(all, plan) {
        if (!Object.keys(plan).length) return [];
        const out = [];
        for (const drive of all) {
            const theirs = drive.windows.concat(drive.locked);
            const system = !!theirs.length, sure = !!drive.windows.length;
            const lost = sure ? "Windows" : "a part locked with BitLocker, most likely Windows";
            const kept = sure ? "Windows on it" : "The part locked with BitLocker";
            if (!(drive.id in plan)) {
                if (system) out.push(["stays", (sure ? "Windows on the " + drive.name : "The " + drive.name + ", locked with BitLocker,") + " stays as it is. Nothing on that drive changes."]);
                continue;
            }
            const { gone, smaller } = plan[drive.id];
            const left = drive.parts.filter(part => !gone.includes(part));
            const hit = theirs.some(part => gone.includes(part));
            if (!left.length) {
                out.push([system ? "windows" : "erased", "Everything on the " + drive.name + " is erased" + (system ? ", and that includes " + lost + ". You can't undo this." : ".")]);
            } else if (gone.length) {
                out.push([hit ? "windows" : "erased", "Part of the " + drive.name + " is erased: " + gone.join(", ") + "." + (hit ? " That includes " + lost + ". You can't undo this." : system ? " " + kept + " stays." : " The rest stays.")]);
            } else {
                out.push(["stays", "Nothing on the " + drive.name + " is erased." + (system ? " " + kept + " stays, next to " + NAME + "." : "")]);
            }
            if (smaller.length) out.push(["erased", "These parts of the " + drive.name + " get smaller: " + smaller.join(", ") + "."]);
        }
        return out;
    }
    // What's on a drive, in a few words.
    function driveHolds(drive) {
        if (drive.windows.length) return ["windows", "Windows is on this drive"];
        if (drive.locked.length) return ["windows", "Locked with BitLocker, most likely Windows"];
        return drive.parts.length ? ["other", "No Windows found, but it has something on it"] : ["empty", "Empty"];
    }
    // "Share disk" is the installer's first choice, and on a full drive it leads to a window
    // where people delete things by hand. With Windows on another drive, the whole drive is
    // what they came for. Never for a drive that may have Windows itself.
    function wantsWhole(all, picked) {
        const has = drive => drive.windows.length + drive.locked.length > 0;
        const mine = all.filter(drive => picked.includes(drive.id));
        return mine.length > 0 && mine.length === picked.length && !mine.some(has) &&
            all.some(drive => !picked.includes(drive.id) && has(drive));
    }
    if (typeof module !== "undefined") { module.exports = { estimator, driveWords, driveHolds, wantsWhole }; return; }   // for the tests
    const estimate = estimator(now);

    // Which drive has Windows, and what happens to each one. Our own look at the
    // drives comes from "switchkit-drives.json", what gets deleted from the
    // installer's own list on the review page. Without both, it says nothing.
    let drives = null, asked = 0;
    function findDrives() {
        if (drives || asked++ > 30) return;
        fetch("switchkit-drives.json", { cache: "no-store" }).then(reply => reply.json())
            .then(all => { drives = all; }).catch(() => { /* not there yet */ });
    }

    function markDrives() {
        for (const drive of drives) {
            const [kind, text] = driveHolds(drive);
            for (const start of ["anaconda-screen-method-disk-selection-menu-item-", "anaconda-screen-method-target-disk-"]) {
                const row = el(start + drive.id);
                if (!row) continue;
                row.setAttribute("data-sk-drive", text);
                row.setAttribute("data-sk-kind", kind);
            }
        }
    }

    // With two drives the installer picks none, and only says "No disks selected".
    // People read that as "it can't find a drive". This shows them, with a real button.
    function offerDrives() {
        const link = el("anaconda-screen-method-change-destination-button");
        let offer = el("sk-pick");
        const picked = document.querySelector('[id^="anaconda-screen-method-target-disk-"]');
        const group = link && link.closest(".pf-v6-c-form__group");
        if (!group || picked || drives.length < 2) {
            if (offer) offer.remove();
            return;
        }
        if (offer) return;
        offer = document.createElement("div");
        offer.id = "sk-pick";
        const title = document.createElement("b");
        title.textContent = "This PC has " + drives.length + " drives. Choose the one for " + NAME + ".";
        offer.appendChild(title);
        for (const drive of drives) {
            const row = document.createElement("p");
            row.textContent = drive.name;
            const what = document.createElement("span");
            const [kind, text] = driveHolds(drive);
            what.className = kind;
            what.textContent = text;
            row.appendChild(what);
            offer.appendChild(row);
        }
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = "Choose a drive";
        button.addEventListener("click", () => link.click());
        offer.appendChild(button);
        group.parentNode.insertBefore(offer, group);
    }

    // Once for each choice of drives, so another choice made by hand stays.
    let wholeFor = "";
    function preferWhole() {
        const start = "anaconda-screen-method-target-disk-";
        const picked = [...document.querySelectorAll('[id^="' + start + '"]')].map(row => row.id.slice(start.length));
        const group = document.querySelector(".anaconda-screen-method-scenario-group");
        const whole = el("anaconda-screen-method-scenario-erase-all");
        if (!picked.length || !group || !whole || whole.disabled || !group.dataset.scenario) return;
        if (wholeFor === picked.join()) return;
        wholeFor = picked.join();
        if (group.dataset.scenario === "use-free-space" && wantsWhole(drives, picked)) whole.click();
    }

    function reviewDrives() {
        const place = el("anaconda-screen-review-target-storage");
        let note = el("sk-drives");
        // "Erase data and install" is only orange by itself when there is data to lose.
        // It says "erase", so ours always is.
        const install = el("installation-next-btn");
        if (install) install.classList.toggle("sk-erase", !!place && /erase/i.test(install.textContent));
        if (!place) {
            if (note) note.remove();
            return;
        }
        const plan = {};
        for (const drive of drives) {
            const table = el("storage-review-table-" + drive.id);
            if (!el("disk-" + drive.id) || !table) continue;
            const marked = kind => [...table.querySelectorAll(".storage-review-table-column-action-" + kind)]
                .map(cell => cell.closest("tr").getAttribute("data-device"));
            plan[drive.id] = { gone: marked("destroy"), smaller: marked("resize") };
        }
        const lines = driveWords(drives, plan);
        const text = JSON.stringify(lines);
        if (note && note.dataset.text === text) return;
        if (note) note.remove();
        if (!lines.length) return;
        note = document.createElement("div");
        note.id = "sk-drives";
        note.dataset.text = text;
        note.setAttribute("role", "status");
        for (const [kind, words] of lines) {
            const line = document.createElement("p");
            line.className = kind;
            line.textContent = words;
            note.appendChild(line);
        }
        // Right under the page's title, where it can't be missed.
        const page = place.closest(".pf-v6-l-stack");
        if (page) page.insertBefore(note, page.children[1] || null);
    }

    function words(seconds) {
        if (seconds === null) return "Working out how long this takes";
        let minutes = Math.ceil(seconds / 60);
        // Don't jump back and forth between two numbers.
        if (shownMinutes && minutes === shownMinutes + 1) minutes = shownMinutes;
        shownMinutes = minutes;
        if (minutes > 1) return "About " + minutes + " minutes left";
        return seconds > 25 ? "About a minute left" : "Almost done";
    }

    function rows(current, detail) {
        [...el("sk-list").children].forEach((row, i) => {
            row.className = i < current ? "done" : i === current ? "now" : "";
            row.querySelector("em").textContent = i <= current && times[i] ? clock((times[i].end || now()) - times[i].start) : "";
            const small = i === 1 && i < current ? copied : i === current ? detail : "";
            row.querySelector("small").textContent = small;
        });
    }

    function show(data) {
        if (!(data.phase in USUAL)) return;
        // Steps only go forward. Anything else is left over from earlier.
        if (phase && ORDER.indexOf(data.phase) < ORDER.indexOf(phase)) return;
        if (!box) open();
        if (!begun) begun = now();
        const current = stepOf(data.phase);
        if (data.phase !== phase) {
            phase = data.phase;
            phaseAt = now();
            if (!times[current]) {
                const before = times[times.length - 1];
                if (before) before.end = now();
                times[current] = { start: now() };
            }
        }
        const { rest, rate } = estimate(data);
        const spent = now() - begun;
        const percent = rest === null ? 1 : Math.min(99, Math.floor(100 * spent / (spent + rest)));
        lastPercent = Math.max(lastPercent, percent);
        el("sk-left").textContent = words(rest);
        el("sk-pct").textContent = lastPercent + "%";
        el("sk-fill").style.width = lastPercent + "%";
        el("sk-bar").setAttribute("aria-valuenow", lastPercent);
        el("sk-step").textContent = "Step " + (current + 1) + " of " + STEPS.length + ": " + STEPS[current].text;
        let detail = "Working";
        if (data.total && data.done >= data.total) {
            detail = "Making sure everything is saved to the disk";
        } else if (data.total) {
            detail = size(data.done) + " of " + size(data.total) + " GB" + (rate > 0 ? ", " + Math.round(rate / 1e6) + " MB a second" : "");
        }
        if (data.phase === "copy" && now() > phaseAt) {
            copied = size(data.total) + " GB, " + Math.round(data.done / (now() - phaseAt) / 1e6) + " MB a second on average";
        }
        rows(current, detail);
        if (!slideAt || now() - slideAt > 15) {
            slide = (slide + 1) % SLIDES.length;
            slideAt = now();
            el("sk-h").textContent = SLIDES[slide][0];
            el("sk-p").textContent = SLIDES[slide][1];
        }
    }

    // The installer's own last page stays underneath. Our buttons press its
    // buttons, so restarting works exactly the way it does without us.
    function done(page) {
        const restart = page.querySelector("button.pf-m-primary");
        if (finished || !box || !restart) return false;
        finished = true;
        times[times.length - 1].end = now();
        const minutes = Math.round((now() - begun) / 60);
        el("sk-name").textContent = NAME + " is installed";
        el("sk-h").textContent = "Done in " + (minutes < 2 ? "about a minute" : minutes + " minutes");
        el("sk-p").textContent = "Restart when you're ready, then sign in with the name and password you picked. " +
            "If this installer comes up again, disconnect the ISO or the USB stick and restart once more.";
        el("sk-work").hidden = true;
        el("sk-done").hidden = false;
        el("sk-key").hidden = false;
        rows(STEPS.length, "");
        el("sk-restart").addEventListener("click", () => {
            el("sk-restart").disabled = true;
            el("sk-restart").textContent = "Restarting";
            restart.click();
        });
        el("sk-stay").addEventListener("click", close);
        el("sk-restart").focus();
        return true;
    }

    async function tick() {
        findDrives();
        if (drives) {
            markDrives();
            offerDrives();
            preferWhole();
            reviewDrives();
        }
        const good = document.querySelector(".anaconda-screen-progress-status-success");
        const over = document.querySelector(".anaconda-screen-progress-status-danger, #critical-error-bz-report-modal, .pf-v6-c-modal-box");
        const installing = document.querySelector("[class*=anaconda-screen-progress-status]");
        if (over || !installing) {
            close();
        } else if (good) {
            if (!finished && !done(good)) close();
        } else {
            try {
                const reply = await fetch("switchkit-progress.json", { cache: "no-store" });
                show(JSON.parse(await reply.text()));
            } catch (e) {
                // Half-written or not there yet. The next look will tell.
            }
        }
        setTimeout(tick, 1000);
    }
    try { localStorage.setItem("shell:style", "dark"); } catch (e) { /* private mode */ }
    document.documentElement.classList.add("pf-v6-theme-dark");
    setTimeout(tick, 1000);
})();
