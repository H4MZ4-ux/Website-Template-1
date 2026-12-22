document.getElementById("year").textContent = new Date().getFullYear();

const menu = document.getElementById("menu");
const nav = document.querySelector(".nav nav");
menu?.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  menu.setAttribute("aria-expanded", String(open));
});
nav?.querySelectorAll("a").forEach(a =>
  a.addEventListener("click", () => {
    nav.classList.remove("open");
    menu?.setAttribute("aria-expanded", "false");
  })
);

// Product config – easy to extend later
// When you add more products, update the Supabase create-checkout function
// to accept a productId and map it to the correct Stripe price / amount.
const PRODUCTS = {
  starter: {
    id: "starter",
    name: "Faceless Fortune System",
    priceDisplay: "£19",
    // Currently the Edge Function hardcodes £19.
    // Later: pass productId so the function can charge different amounts.
  }
  // Future example:
  // pro: { id: "pro", name: "Faceless Pro System", priceDisplay: "£47" }
};

const button = document.querySelector(".checkout");
const status = document.querySelector(".status");
const params = new URLSearchParams(location.search);

if (params.get("purchase") === "success" && status) {
  status.textContent = "Payment completed. Check your inbox for your secure download link.";
  history.replaceState({}, document.title, location.pathname + "#buy");
}

button?.addEventListener("click", async () => {
  const productId = button.dataset.product || "starter";
  const product = PRODUCTS[productId] || PRODUCTS.starter;

  const c = window.FACELESS_FORTUNE_CONFIG || {};
  if (!c.supabaseUrl || !c.supabaseAnonKey) {
    if (status) status.textContent = "Checkout configuration is missing. Please contact support.";
    return;
  }

  button.disabled = true;
  button.setAttribute("aria-busy", "true");
  if (status) status.textContent = "Preparing secure checkout…";

  try {
    const r = await fetch(
      c.supabaseUrl.replace(/\/$/, "") + "/functions/v1/create-checkout",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          apikey: c.supabaseAnonKey,
          Authorization: "Bearer " + c.supabaseAnonKey
        },
        // productId is sent so the Edge Function can support multiple products later
        body: JSON.stringify({ productId: product.id })
      }
    );

    const raw = await r.text();
    let data = {};
    try {
      data = raw ? JSON.parse(raw) : {};
    } catch {
      data = { error: raw || "The payment service returned an unreadable response." };
    }

    if (!r.ok || !data.url) {
      throw new Error(data.error || "Checkout failed (HTTP " + r.status + ").");
    }

    location.assign(data.url);
  } catch (e) {
    if (status) {
      status.textContent =
        e instanceof TypeError
          ? "Could not reach secure checkout. Check your connection and try again."
          : e.message || "Please try again.";
    }
    button.disabled = false;
    button.removeAttribute("aria-busy");
  }
});
