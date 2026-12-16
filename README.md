# Faceless Fortune

A responsive storefront for **The First £1K Faceless Side-Hustle System**, priced at **£19 GBP**.

## Production architecture
- Static HTML/CSS/JavaScript on Vercel
- GitHub source: H4MZ4-ux/Website-Template-1
- Supabase project: `lmmyuhkmkdkkqjpwesuo` (EU West 2)
- Stripe Checkout via Supabase Edge Function `create-checkout`
- Stripe webhook via `stripe-webhook`
- Private Supabase Storage bucket: `digital-products`
- Order records in `public.digital_orders`
- Resend email delivery with seven-day signed PDF links

## Public browser config
`config.js` contains only the Supabase project URL and legacy anon/public key. These are public browser credentials. Never place Stripe secret keys, Stripe webhook secrets, Resend API keys, or the Supabase service-role key in this file or any other client-side file.

## Required Supabase Edge Function secrets
Set these in Supabase Dashboard → Project Settings → Edge Functions → Secrets:
- `STRIPE_SECRET_KEY` — Stripe restricted/secret key for the correct live or test mode
- `STRIPE_WEBHOOK_SECRET` — signing secret for the Stripe webhook endpoint
- `SUPABASE_SERVICE_ROLE_KEY` — service-role key for server-side order and private-file access
- `RESEND_API_KEY` — Resend API key
- `DELIVERY_FROM` — verified sender, e.g. `Faceless Fortune <downloads@your-verified-domain>`
- `SITE_URL` — canonical storefront URL, e.g. `https://faceless-fortune.vercel.app`

## Required setup before taking payments
1. In Supabase Storage, upload the paid product PDF to the private `digital-products` bucket with the exact object path `starter-guide.pdf`.
2. Configure a Stripe webhook pointing to `https://lmmyuhkmkdkkqjpwesuo.supabase.co/functions/v1/stripe-webhook` for `checkout.session.completed` and `checkout.session.async_payment_succeeded`. Add its signing secret as `STRIPE_WEBHOOK_SECRET`.
3. Add the required Edge Function secrets above. Never commit secrets.
4. Verify the sender domain in Resend and use that address for `DELIVERY_FROM`.
5. Test with Stripe test mode first, including successful checkout, declined payment and delivery email. Then configure live keys and repeat a small real purchase/refund before advertising.

## Payment security
The checkout function sets the price server-side to GBP 19.00; it does not accept a price from the browser. The webhook verifies Stripe's signature and only delivers after Stripe confirms payment. The PDF bucket is private and the email link expires after seven days.
