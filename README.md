# 217 Direct

Static wholesale catalogue and trade enquiry website for 217 Direct Ltd. The existing GitHub repository and Vercel project serve the site.

## Work locally

1. Run `npm ci` and `npm run build`.
2. Run `npm start` and visit `http://localhost:4173/`.
3. Keep generated files in `public/` in sync when changing the site. Vercel serves the checked-in build.

Page rendering lives in `src/`, with category and Home copy in `content/`. The image manifest records the source, licence and dimensions for catalogue photographs. `src/vercel-template.json` is the source for the generated Vercel configuration. Preview SEO settings are the default.

## Online enquiries

The existing enquiry function supports one of these delivery options.

- Set the server-only `RESEND_API_KEY` for the Production environment on the Vercel project serving the custom domain. Verify `217direct.co.uk` in the Resend account that issued the key. The default sender is `217 Direct Website <website@217direct.co.uk>` and enquiries go to `info@217direct.co.uk`. Use the optional `RESEND_FROM` only to select a different address on a domain verified in that account.
- Set the optional server-only `RESEND_CC` to one authorised email address to copy it on Contact and Trade account enquiries sent through Resend. This setting applies to website submissions. Direct incoming mail requires forwarding at the service receiving that mail.
- Set the server-only `ENQUIRY_FORWARD_URL` to an HTTPS form processing endpoint configured to forward enquiries to the business mailbox.

Redeploy after changing environment variables. A GET request to `/api/enquiry/` reports whether a transport is configured. When no transport is configured, the website directs visitors to phone and WhatsApp. The function does not store enquiries. Verify receipt in the business inbox after configuring delivery. Keep credentials in Vercel project environment variables.

### Direct inbox forwarding

1. For mail received by Resend, add an `email.received` webhook at `https://www.217direct.co.uk/api/resend-inbound/` and set its signing secret as a Production `RESEND_WEBHOOK_SECRET` in Vercel.
2. Use the same `RESEND_CC` as the forwarding destination. The webhook needs a Resend key with Full access in the receiving account. Set `RESEND_INBOUND_API_KEY` if the website's `RESEND_API_KEY` has sending access only.
3. Redeploy. Check the webhook delivery and destination inbox with a new email to `info@217direct.co.uk`.

The webhook only forwards signed `email.received` events addressed to `info@217direct.co.uk`. It skips messages already addressed to the copy recipient. The original email is attached as an `.eml` file, including its attachments. If a different mail provider receives the message, configure forwarding there.

## Launch information

The public Vercel preview is excluded from indexing. See [stock photo credits](docs/stock-credits.md) and the [image inventory](docs/image-report.csv).
