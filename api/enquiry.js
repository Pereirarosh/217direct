import { copyRecipient, defaultSender, recipient } from '../src/email-routing.js';

const types = ["Repair shop","Shop or market trader","Online seller","Business or office","Other trade buyer"];
const purposes = ['account', 'price-list', 'both'];
const spendOptions = ['under-250', '250-999', '1000-4999', '5000-plus', 'unsure'];
const support = 'Please call or WhatsApp 07346 814352 to speak to us.';
const confirmationUrl = '/thank-you/#enquiry-confirmation';

function requestData(raw) {
  if (raw === null || typeof raw === 'undefined') return {};
  if (typeof raw === 'string' || Buffer.isBuffer(raw)) {
    const text = String(raw);
    if (Buffer.byteLength(text) > 16384) throw new Error('Request too long');
    return text.trim().startsWith('{') ? JSON.parse(text) : Object.fromEntries(new URLSearchParams(text));
  }
  if (typeof raw !== 'object' || Buffer.byteLength(JSON.stringify(raw)) > 16384 || Array.isArray(raw)) throw new Error('Invalid request');
  return raw;
}

function validate(data, now) {
  const get = key => typeof data[key] === 'string' ? data[key].trim() : '';
  const enquiry = Object.fromEntries(['kind','name','business','type','purpose','email','phone','postcode','spend','message'].map(key => [key,get(key)]));
  const { kind, name, business, type, purpose, email, phone, postcode, spend, message } = enquiry;
  const fields = {};
  const bounded = (value, min, max) => value.length >= min && value.length <= max;
  if (!['trade', 'contact'].includes(kind)) return { fields, issue:'Choose a trade or contact enquiry.' };
  if (get('website')) return { fields, issue:'This form submission could not be accepted.' };
  const started = get('started');
  if (started && (!/^\d{13}$/.test(started) || now - Number(started) < 850 || now - Number(started) > 86400000)) {
    return { fields, issue:'The form timing could not be confirmed. Refresh the page and try again.' };
  }
  if (!bounded(name,2,100)) fields.name = 'Enter your name using between 2 and 100 characters.';
  if (!bounded(email,5,254) || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) fields.email = 'Enter a valid email address.';
  if ((phone || kind === 'trade') && (!bounded(phone,7,35) || !/^[+\d() .-]+$/.test(phone) || phone.replace(/\D/g,'').length < 7)) {
    fields.phone = 'Enter a valid telephone number.';
  }
  if (!bounded(message,10,3000)) fields.message = 'Enter a message between 10 and 3,000 characters.';
  if (get('consent') !== 'yes') fields.consent = 'Select the privacy acknowledgement before you send the form.';
  if (kind === 'trade') {
    if (!bounded(business,2,140)) fields.business = 'Enter your business name.';
    if (!types.includes(type)) fields.type = 'Choose a business type.';
    if (!purposes.includes(purpose)) fields.purpose = 'Choose an enquiry type.';
    if (!/^[a-z]{1,2}\d[a-z\d]?\s*\d[a-z]{2}$/i.test(postcode) || postcode.length > 12) fields.postcode = 'Enter a valid UK postcode.';
    if (spend && !spendOptions.includes(spend)) fields.spend = 'Choose a listed estimate or leave this field blank.';
  }
  return { fields, enquiry };
}

function deliverStatus(req, res, code, result) {
  res.setHeader('Cache-Control','no-store');
  res.setHeader('X-Robots-Tag','noindex, follow');
  if (req.method === 'GET' || String(req.headers.accept || '').includes('application/json')) {
    res.setHeader('Content-Type','application/json; charset=utf-8');
    return res.status(code).end(JSON.stringify(result));
  }
  if (result.ok) {
    res.setHeader('Location', confirmationUrl);
    return res.status(303).end();
  }
  const escape = text => String(text).replace(/[&<>"]/g, ch => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[ch]));
  const details = Object.values(result.fields || {}).map(issue => `<li>${escape(issue)}</li>`).join('');
  res.setHeader('Content-Type','text/html; charset=utf-8');
  return res.status(code).end(`<!doctype html><html lang="en-GB"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Enquiry could not be sent</title><link rel="stylesheet" href="/assets/site.min.css"><main class="section shell"><h1>Enquiry could not be sent</h1><p>${escape(result.message)}</p>${details ? `<ul>${details}</ul>` : ''}<p><a href="/contact/">Return to Contact</a> or <a href="/trade-account/">return to Trade Account</a>.</p><p>${support}</p></main></html>`);
}

export default async function enquiry(req, res) {
  const forward = process.env.ENQUIRY_FORWARD_URL?.trim();
  const resendKey = process.env.RESEND_API_KEY?.trim();
  const sender = process.env.RESEND_FROM?.trim() || defaultSender;
  const configured = Boolean(forward || resendKey);
  if (req.method === 'GET') return deliverStatus(req, res, 200, { configured });
  if (req.method !== 'POST') {
    res.setHeader('Allow','GET, POST');
    return deliverStatus(req,res,405,{ok:false,message:'Use the trade or contact form to send an enquiry.'});
  }
  const origin = req.headers.origin;
  if (origin) {
    try {
      if (new URL(origin).host.toLowerCase() !== String(req.headers.host).toLowerCase()) {
        return deliverStatus(req,res,403,{ok:false,message:'Please send the enquiry directly from the website.'});
      }
    } catch {
      return deliverStatus(req,res,403,{ok:false,message:'Please send the enquiry directly from the website.'});
    }
  }
  let validated;
  try {
    validated = validate(requestData(req.body),Date.now());
  } catch {
    return deliverStatus(req,res,400,{ok:false,message:'The form data could not be read. Please try again.'});
  }
  if (validated.issue || Object.keys(validated.fields).length) {
    return deliverStatus(req,res,422,{ok:false,message:validated.issue || 'Check the highlighted fields and try again.',fields:validated.fields});
  }
  if (!configured) {
    return deliverStatus(req,res,503,{ok:false,message:'We can’t receive online enquiries right now. '+support});
  }
  try {
    let response;
    if (forward) {
      const url = new URL(forward);
      if (url.protocol !== 'https:') throw new Error('HTTPS required');
      response = await fetch(url, {
        method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
        body:JSON.stringify({...validated.enquiry,privacyAcknowledged:true}),
        signal:AbortSignal.timeout(8000),redirect:'error',
      });
    } else {
      const {kind, email} = validated.enquiry;
      const copyAddress = copyRecipient();
      const text = Object.entries(validated.enquiry)
        .filter(([, value]) => value)
        .map(([key,value]) => key[0].toUpperCase()+key.slice(1)+': '+value).join('\n');
      response = await fetch('https://api.resend.com/emails', {
        method:'POST',headers:{'Content-Type':'application/json',Authorization:'Bearer '+resendKey},
        body:JSON.stringify({
          from: sender,
          to: [recipient],
          ...(copyAddress ? {cc: [copyAddress]} : {}),
          reply_to: email,
          subject: kind === 'trade' ? 'New 217 Direct trade enquiry' : 'New 217 Direct contact enquiry',
          text,
        }),
        signal:AbortSignal.timeout(8000),redirect:'error',
      });
    }
    if (!response.ok) {
      console.error('217 Direct enquiry provider returned a non-success status', response.status);
      return deliverStatus(req,res,502,{ok:false,message:'We couldn’t send your enquiry. '+support});
    }
    return deliverStatus(req,res,200,{ok:true,redirectUrl:confirmationUrl,message:'Thanks. Your enquiry has been sent.'});
  } catch {
    return deliverStatus(req,res,502,{ok:false,message:'We couldn’t confirm that your enquiry was sent. '+support});
  }
}
