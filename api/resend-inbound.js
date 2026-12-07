import { Resend } from 'resend';
import { copyRecipient, defaultSender, recipient } from '../src/email-routing.js';

const maxBodyBytes = 262144;

function listedRecipients({ to, cc, bcc }) {
  return [to, cc, bcc].flatMap(list => Array.isArray(list) ? list : [])
    .filter(address => typeof address === 'string')
    .map(address => (address.match(/<([^<>]+)>\s*$/)?.[1] ?? address).trim().toLowerCase());
}

export default async function resendInbound(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).end();
  }

  const destination = copyRecipient();
  const apiKey = process.env.RESEND_INBOUND_API_KEY?.trim() || process.env.RESEND_API_KEY?.trim();
  const webhookSecret = process.env.RESEND_WEBHOOK_SECRET?.trim();
  if (!destination || !apiKey || !webhookSecret) return res.status(503).end();

  const headers = {
    id: req.headers['svix-id'] ?? req.headers['webhook-id'],
    timestamp: req.headers['svix-timestamp'] ?? req.headers['webhook-timestamp'],
    signature: req.headers['svix-signature'] ?? req.headers['webhook-signature'],
  };
  if (Object.values(headers).some(value => typeof value !== 'string' || !value)) {
    return res.status(401).end();
  }

  const resend = new Resend(apiKey);
  let event;
  try {
    const chunks = [];
    let bytes = 0;
    for await (const chunk of req) {
      bytes += chunk.length;
      if (bytes > maxBodyBytes) return res.status(413).end();
      chunks.push(chunk);
    }
    const payload = Buffer.concat(chunks).toString('utf8');
    event = resend.webhooks.verify({ payload, headers, webhookSecret });
  } catch {
    return res.status(401).end();
  }

  if (event?.type !== 'email.received') return res.status(200).end();
  const { data } = event;
  if (typeof data?.email_id !== 'string' || !/^[\da-f]{8}(?:-[\da-f]{4}){3}-[\da-f]{12}$/i.test(data.email_id)) {
    return res.status(400).end();
  }
  const addresses = listedRecipients(data);
  if (!addresses.includes(recipient) || addresses.includes(destination.toLowerCase())) {
    return res.status(200).end();
  }

  try {
    const { error } = await resend.emails.receiving.forward({
      emailId: data.email_id,
      to: destination,
      from: process.env.RESEND_FROM?.trim() || defaultSender,
      passthrough: false,
      text: `Original sender: ${data.from || 'Unavailable'}\n\nOpen the attached message to read the email and its attachments.`,
    }, {
      signal: AbortSignal.timeout(20000),
      idempotencyKey: `217direct/inbound/${data.email_id}`,
    });
    if (!error) return res.status(200).end();
    console.error('217 Direct inbox forwarding failed', error.name, error.statusCode);
  } catch {
    console.error('217 Direct inbox forwarding could not be completed');
  }
  return res.status(502).end();
}
