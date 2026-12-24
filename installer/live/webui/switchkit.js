// The screen people see while files are being copied: a real progress bar, a
// few slides and a details box. The installer's own page keeps running behind
// it and comes back for the result, good or bad.
(function () {
    "use strict";
    const NAME = "@DISTRO@";
    const VERSION = "@VERSION@";

    // Share of the whole bar each step gets.
    const STEPS = {
        copy:   { from: 0,  to: 62,  text: "Copying " + NAME + " to your disk" },
        deploy: { from: 62, to: 70,  text: "Putting the system together" },
        setup:  { from: 70, to: 74,  text: "Setting up startup and your account" },
        apps:   { from: 74, to: 95,  text: "Copying the apps that come with it" },
        finish: { from: 95, to: 99,  text: "Finishing up" },
    };
    const SLIDES = [
        ["Free, and it stays free", NAME + " costs nothing. No ads, no bloatware, no subscription. You sign in with a name and password that stay on this PC."],
        ["Your Windows habits still work", "Start menu, taskbar, Ctrl+Shift+Esc for the task manager, Windows+Shift+S for a screenshot."],
        ["Games", "Steam comes installed and runs many Windows games through Proton. Some online games block Linux with their anti-cheat, so check yours at areweanticheatyet.com."],
        ["One app for your RGB lights", "OpenRGB controls the lights on many keyboards, mice, fans, memory and graphics cards. No separate app for every brand. Install it from the welcome window."],
        ["See your PC at work", "Command Center shows your processor, memory, disks and network right on the desktop. Turn it off with one click."],
        ["Virtual machines built in", "Run another system in a window, at close to full speed. The software for it is already installed."],
        ["Your apps", "The folder \"Get your Windows apps\" on your desktop has Discord, Zoom, Chrome, Spotify and more. Double-click one to install it."],
        ["No Copilot. No AI unless you ask", "Windows 11 comes with Copilot. Framewraith comes with no AI assistant at all. If you want Claude or ChatGPT, you add it yourself."],
        ["Pick your look", "Windows 11, Windows 10 or Mac style, with or without the live info panel. The welcome page lets you switch any time."],
        ["You can always go back", "Updates keep the previous version. If one causes trouble, go back to the last one from the Updates window."],
        ["Linux is already around you", "Android phones, the Steam Deck and all 500 of the world's fastest supercomputers run on Linux."],
        ["Where the name comes from", "A wraith is a ghost. " + NAME + " is made to stay out of your way: quiet in the background, fast when you play."],
    ];

    let box = null, slide = -1, slideAt = 0, lastPhase = null, lastPercent = 0, samples = [];
    const el = id => document.getElementById(id);
    const size = n => (n / 1e9).toFixed(1) + " GB";

    function log(line) {
        const pre = el("sk-log");
        pre.textContent += new Date().toTimeString().slice(0, 8) + "  " + line + "\n";
        pre.scrollTop = pre.scrollHeight;
    }

    function open() {
        box = document.createElement("div");
        box.id = "sk";
        box.innerHTML = '<div class="in"><div class="top"><img src="switchkit-logo.svg" alt=""><div><b id="sk-name"></b><span id="sk-version"></span></div></div>' +
            '<div class="slide"><h2 id="sk-h"></h2><p id="sk-p"></p></div>' +
            '<div class="row"><strong id="sk-step"></strong><span id="sk-pct"></span></div>' +
            '<div class="bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" id="sk-bar"><i id="sk-fill"></i></div>' +
            '<div class="note" id="sk-note"></div><button id="sk-more" aria-expanded="false">Show details</button><pre id="sk-log" hidden></pre></div>';
        document.body.appendChild(box);
        el("sk-name").textContent = "Installing " + NAME;
        el("sk-version").textContent = VERSION;
        el("sk-more").addEventListener("click", () => {
            const pre = el("sk-log");
            pre.hidden = !pre.hidden;
            el("sk-more").textContent = pre.hidden ? "Show details" : "Hide details";
            el("sk-more").setAttribute("aria-expanded", String(!pre.hidden));
            pre.scrollTop = pre.scrollHeight;
        });
    }

    function close() {
        if (box) box.remove();
        box = null;
    }

    // Minutes left in this step, from the speed over the last 30 seconds.
    function left(data) {
        const now = Date.now() / 1000;
        samples.push([now, data.done]);
        while (samples.length > 2 && now - samples[0][0] > 30) samples.shift();
        const seconds = now - samples[0][0], moved = data.done - samples[0][1];
        if (seconds < 10 || moved <= 0) return "";
        const minutes = Math.ceil((data.total - data.done) / (moved / seconds) / 60);
        return minutes <= 1 ? ". Less than a minute left in this step" : ". About " + minutes + " minutes left in this step";
    }

    function show(data) {
        const step = STEPS[data.phase];
        if (!step) return;
        if (!box) open();
        if (data.phase !== lastPhase) {
            lastPhase = data.phase;
            samples = [];
            log(step.text);
        }
        const part = data.total ? Math.min(1, data.done / data.total) : 0;
        const percent = Math.max(lastPercent, Math.floor(step.from + part * (step.to - step.from)));
        if (percent >= lastPercent + 5 && data.total) log(size(data.done) + " of " + size(data.total) + ", " + data.files + " files");
        lastPercent = percent;
        el("sk-step").textContent = step.text;
        el("sk-pct").textContent = percent + "%";
        el("sk-fill").style.width = percent + "%";
        el("sk-bar").setAttribute("aria-valuenow", percent);
        el("sk-note").textContent = data.total ? size(data.done) + " of " + size(data.total) + left(data) : "This step has no numbers to show, but it is working.";
        if (Date.now() - slideAt > 15000) {
            slide = (slide + 1) % SLIDES.length;
            slideAt = Date.now();
            el("sk-h").textContent = SLIDES[slide][0];
            el("sk-p").textContent = SLIDES[slide][1];
        }
    }

    async function tick() {
        const over = document.querySelector(".anaconda-screen-progress-status-success, .anaconda-screen-progress-status-danger, #critical-error-bz-report-modal, .pf-v6-c-modal-box");
        const installing = document.querySelector("[class*=anaconda-screen-progress-status]");
        if (over || !installing) {
            close();
        } else {
            try {
                const reply = await fetch("switchkit-progress.json", { cache: "no-store" });
                show(JSON.parse(await reply.text()));
            } catch (e) {
                // Half-written or not there yet. The next look will tell.
            }
        }
        setTimeout(tick, 1500);
    }
    try { localStorage.setItem("shell:style", "dark"); } catch (e) { /* private mode */ }
    document.documentElement.classList.add("pf-v6-theme-dark");
    setTimeout(tick, 1500);
})();
