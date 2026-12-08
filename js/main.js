// The Luxe and Lash — small enhancements (site works without JS)
document.documentElement.classList.add("js");

// Mobile menu
const toggle = document.querySelector(".nav-toggle");
const links = document.getElementById("nav-links");
if (toggle && links) {
  toggle.addEventListener("click", () => {
    const open = toggle.getAttribute("aria-expanded") === "true";
    toggle.setAttribute("aria-expanded", String(!open));
    toggle.setAttribute("aria-label", open ? "Open menu" : "Close menu");
    links.classList.toggle("open", !open);
  });
}

// Reveal on scroll
const items = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
  items.forEach((el) => io.observe(el));
} else {
  items.forEach((el) => el.classList.add("in"));
}

// Current year
document.querySelectorAll("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });

// Pre-select a service from ?service=Name on the booking page
const params = new URLSearchParams(location.search);
const wanted = params.get("service");
const svcSelect = document.querySelector('select[name="service"]');
if (wanted && svcSelect) {
  const norm = (s) => s.toLowerCase().replace(/&/g, "and").replace(/\s+/g, " ").trim();
  const match = [...svcSelect.options].find((o) => norm(o.text) === norm(wanted));
  if (match) svcSelect.value = match.value || match.text;
}

// Forms: submit to Formspree without leaving the page
document.querySelectorAll("form[data-ajax]").forEach((form) => {
  form.addEventListener("submit", async (ev) => {
    const status = form.querySelector(".form-status");
    if (form.action.includes("YOUR_FORM_ID")) {
      ev.preventDefault();
      status.className = "form-status err";
      status.textContent = "Online form is not set up yet. Please call or message us on Instagram.";
      return;
    }
    ev.preventDefault();
    const btn = form.querySelector('button[type="submit"]');
    btn.disabled = true;
    status.className = "form-status";
    status.textContent = "Sending…";
    try {
      const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
      if (!res.ok) throw new Error(String(res.status));
      form.reset();
      status.className = "form-status ok";
      status.textContent = "Thank you! We'll get back to you within 24 hours.";
    } catch (err) {
      status.className = "form-status err";
      status.textContent = "Sorry, something went wrong. Please try again or call us.";
    } finally {
      btn.disabled = false;
    }
  });
});
