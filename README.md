# Faceless Fortune

Practical system for building a **faceless short-form content service business** (video editing / content repurposing for creators & businesses).

**Current product:** The Faceless Fortune System — £19 one-time digital download.

---

## Architecture

| Layer | Details |
|-------|--------|
| Frontend | Static HTML / CSS / JS on Vercel |
| Repo | `H4MZ4-ux/Website-Template-1` |
| Backend | Supabase project `lmmyuhkmkdkkqjpwesuo` (EU West 2) |
| Payments | Stripe Checkout via Edge Function `create-checkout` |
| Webhook | `stripe-webhook` → creates order + sends download email |
| Delivery | Private Supabase Storage bucket `digital-products` + Resend |
| Orders | Table `public.digital_orders` |
| Daily content | GitHub Action + `social/generate_daily_video.py` |

---

## Public config (`config.js`)

Contains only the Supabase project URL and anon/public key.  
**Never** put Stripe secrets, webhook secrets, Resend keys, or the service-role key in client-side files.

---

## Required Supabase Edge Function secrets

Set in Supabase Dashboard → Project Settings → Edge Functions → Secrets:

- `STRIPE_SECRET_KEY`
- `STRIPE_WEBHOOK_SECRET`
- `SUPABASE_SERVICE_ROLE_KEY`
- `RESEND_API_KEY`
- `DELIVERY_FROM` (e.g. `Faceless Fortune <downloads@your-domain>`)
- `SITE_URL` (canonical storefront URL)

---

## Product expansion (ready for later)

The frontend already sends a `productId` to the `create-checkout` function:

```js
body: JSON.stringify({ productId: "starter" })
```

Right now the Edge Function still hardcodes £19.  
When you want to add more products (e.g. a £47 Pro version):

1. Update the `create-checkout` Edge Function to map `productId` → correct amount / Stripe Price ID.
2. Add the new product to the `PRODUCTS` object in `script.js`.
3. Add a second buy button or a product selector on the page.
4. Upload the new PDF to the private `digital-products` bucket.
5. Update the webhook / delivery logic if the file name or email content needs to change.

This structure is intentional so adding products later is straightforward.

---

## Setup checklist before taking real payments

1. Upload the paid product PDF to the private `digital-products` bucket as `starter-guide.pdf` (or the name your webhook expects).
2. Configure Stripe webhook → `https://lmmyuhkmkdkkqjpwesuo.supabase.co/functions/v1/stripe-webhook` for `checkout.session.completed` (and async success if needed).
3. Add all required Edge Function secrets.
4. Verify the sender domain in Resend.
5. Test fully in Stripe test mode (success, decline, email delivery).
6. Switch to live keys and do one small real purchase + refund test.

---

## Daily faceless videos

- Script: `social/generate_daily_video.py`
- Trigger: GitHub Action `.github/workflows/daily-faceless-video.yml` (runs daily + on manual dispatch)
- Output: `social/latest.mp4` + `social/latest.json`

The scripts are written to give real value while soft-selling the system. No income guarantees.

---

## Design & copy principles

- Honest (no fake income promises)
- Service-business focused (not “become a faceless influencer”)
- Clear packages, outreach, delivery and tracking
- Easy to extend with higher-ticket digital products later

---

## Contact

hello@facelessfortune.co.uk
