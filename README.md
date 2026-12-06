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
- Set the server-only `ENQUIRY_FORWARD_URL` to an HTTPS form processing endpoint configured to forward enquiries to the business mailbox.

Redeploy after changing environment variables. A GET request to `/api/enquiry/` reports whether a transport is configured. When no transport is configured, the website directs visitors to phone and WhatsApp. The function does not store enquiries. Verify receipt in the business inbox after configuring delivery. Keep credentials in Vercel project environment variables.

## Launch information

The public Vercel preview is excluded from indexing. See [stock photo credits](docs/stock-credits.md) and the [image inventory](docs/image-report.csv).
