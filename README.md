# 217 Direct

Static wholesale catalogue and trade enquiry website for 217 Direct Ltd. The existing GitHub repository and Vercel project serve the site.

## Work locally

1. Run `npm ci` and `npm run build`.
2. Run `npm start` and visit `http://localhost:4173/`.
3. Keep generated files in `public/` in sync when changing the site. Vercel serves the checked-in build.

Page rendering lives in `src/`, with category and Home copy in `content/`. The image manifest records the source, licence and dimensions for catalogue photographs. `src/vercel-template.json` is the source for the generated Vercel configuration. Preview SEO settings are the default.

## Online enquiries

The existing enquiry function supports one of these delivery options.

- Set the server-only `RESEND_API_KEY` and `RESEND_FROM` to the API key and an address on the verified sender domain. The recipient is `info@217direct.co.uk`.
- Set the server-only `ENQUIRY_FORWARD_URL` to an HTTPS form processing endpoint configured to forward enquiries to the business mailbox.

When neither route is configured, the website gives visitors the phone and email alternatives. The function does not store enquiries. Verify delivery to the business inbox after setting a transport. Keep credentials in Vercel project environment variables.

## Launch information

The public Vercel preview is excluded from indexing. See [stock photo credits](docs/stock-credits.md) and the [image inventory](docs/image-report.csv).
