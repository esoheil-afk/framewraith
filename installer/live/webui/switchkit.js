// The screen people see while files are being copied: a real progress bar, a
// few slides and a details box. The installer's own page keeps running behind
// it and comes back for the result, good or bad.
(function () {
    "use strict";
    const NAME = "@DISTRO@";
    const VERSION = "@VERSION@";

    // What the person sees, and which of the installer's phases belong to it.
    // USUAL is how long each phase takes compared to the others, from Sam's
    // laptop. The copy shows how fast this PC is, and the rest follows from it.
    // Faster PCs finish "deploy" much sooner than this. Better early than late.
    const STEPS = [
        { text: "Preparing your disk", phases: ["waiting"] },
        { text: "Copying " + NAME, phases: ["copy"] },
        { text: "Setting up startup and your account", phases: ["deploy", "setup"] },
        { text: "Copying the apps and finishing up", phases: ["apps", "finish"] },
    ];
    const USUAL = { waiting: 12, copy: 205, deploy: 147, setup: 7, apps: 50, finish: 45 };
    const ORDER = Object.keys(USUAL);
    const SLIDES = [
        ["Free, and it stays free", "No ads, no bloatware, no subscription. Your name and password stay on this PC."],
        ["Your Windows habits still work", "Start menu, taskbar, Ctrl+Shift+Esc for the task manager, Windows+Shift+S for a screenshot."],
        ["Games", "Steam is installed and runs many Windows games. Some online games block Linux, so check yours at areweanticheatyet.com."],
        ["Your apps", "Double-click \"Get your Windows apps\" on your desktop. Discord, Zoom, Spotify and more, one click each."],
        ["Lockdown", "Ctrl+Shift+F12 cuts the network, clears the clipboard and locks the screen. It never deletes your files."],
        ["Privacy you can switch on", "Encrypted site lookups and a different hardware address on each Wi-Fi network. A green shield near the clock shows it's on."],
        ["You can always go back", "Updates keep the version before. If one causes trouble, go back from the Updates page. Your files stay."],
        ["Back up your files", "Pika Backup copies them to a USB drive, by itself if you like. Install it from the welcome window."],
        ["No Copilot. No AI unless you ask", NAME + " comes with no AI assistant. If you want one, you add it yourself."],
        ["Pick your look", "Windows 11, Windows 10 or Mac style, for gaming, work or a bit of both. Switch any time."],
        ["See your PC at work", "Command Center shows your processor, memory, disks and network on the desktop. One click turns it off."],
        ["Stuck? Type a word", "Open Help in the start menu and type a word like clock, printer or internet."],
        ["Virtual machines built in", "Run another system in a window, at close to full speed."],
        ["Linux is already around you", "Android phones, the Steam Deck and all 500 of the world's fastest supercomputers run on Linux."],
        ["Where the name comes from", "A wraith is a ghost. " + NAME + " stays out of your way: quiet in the background, fast when you play."],
    ];

    let box = null, slide = -1, slideAt = 0, finished = false;
    let begun = 0, phase = null, phaseAt = 0, slower = 1, lastPercent = 0, shownMinutes = 0;
    let samples = [], times = [], copied = "";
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

    // Bytes per second over the last 30 seconds, or 0 when it's too early to say.
    function speed(data) {
        samples.push([now(), data.done]);
        while (samples.length > 2 && now() - samples[0][0] > 30) samples.shift();
        const seconds = now() - samples[0][0];
        return seconds < 8 ? 0 : (data.done - samples[0][1]) / seconds;
    }

    // Seconds left for the whole install, or null when it's too early to say.
    function left(data, rate) {
        const here = now() - phaseAt;
        let rest;
        if (data.phase === "waiting") return null;
        if (data.phase === "copy") {
            // The copy starts slowly, so go by the last 30 seconds, not all of it.
            if (rate <= 0) return null;
            slower = Math.max(0.3, data.total / rate / USUAL.copy);
            if (here < 35) return null;
            rest = (data.total - data.done) / rate;
        } else if (data.phase === "apps" && rate > 0) {
            rest = (data.total - data.done) / rate;
        } else {
            rest = USUAL[data.phase] * slower - here;
        }
        // A step can always take a bit longer than expected.
        rest = Math.max(rest, 4);
        for (const later of ORDER.slice(ORDER.indexOf(data.phase) + 1)) rest += USUAL[later] * slower;
        return rest;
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
            samples = [];
            if (!times[current]) {
                const before = times[times.length - 1];
                if (before) before.end = now();
                times[current] = { start: now() };
            }
        }
        const rate = data.total ? speed(data) : 0;
        const rest = left(data, rate);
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
            "If a blue screen asks to enroll a key, that's Secure Boot: pick Enroll MOK, Continue, Yes, and type universalblue. " +
            "If this installer comes up again, disconnect the ISO or the USB stick and restart once more.";
        el("sk-work").hidden = true;
        el("sk-done").hidden = false;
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
