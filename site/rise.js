// Parts of the page come up softly when you scroll to them. Without this script, or with
// "reduce motion" on, everything is simply there.
if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    document.documentElement.classList.add("rising");
    const seen = new IntersectionObserver(all => all.forEach(one => {
        if (one.isIntersecting) { one.target.classList.add("up"); seen.unobserve(one.target); }
    }), { rootMargin: "0px 0px -12% 0px" });
    document.querySelectorAll(".rise").forEach(one => seen.observe(one));
}
