/* Local preview with the same endpoint and headers used on Vercel. */
import { createServer } from 'node:http';
import { createReadStream, readFileSync, statSync } from 'node:fs';
import { createGzip } from 'node:zlib';
import { extname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import enquiry from '../api/enquiry.js';
import resendInbound from '../api/resend-inbound.js';

const base = process.env.SITE_OUTPUT ? resolve(process.env.SITE_OUTPUT) + '/' : fileURLToPath(new URL('../public/',import.meta.url));
const config = JSON.parse(readFileSync(process.env.SITE_CONFIG || new URL('../vercel.json',import.meta.url),'utf8'));
const contentTypes = {
  '.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8',
  '.svg':'image/svg+xml','.ico':'image/x-icon','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg',
  '.woff2':'font/woff2','.xml':'application/xml; charset=utf-8','.webmanifest':'application/manifest+json','.txt':'text/plain; charset=utf-8',
};

createServer(async (req,res) => {
  const path = new URL(req.url,'http://localhost').pathname;
  for (const rule of config.headers) {
    const pattern = rule.source.replace(':path*','.*');
    if (new RegExp(`^${pattern}$`).test(path)) for (const {key,value} of rule.headers) res.setHeader(key,value);
  }
  res.status = code => { res.statusCode=code; return res; };
  if (/^\/api\/resend-inbound\/?$/.test(path)) return resendInbound(req,res);
  if (/^\/api\/enquiry\/?$/.test(path)) {
    const chunks = [];
    let bytes = 0;
    for await (const chunk of req) {
      bytes += chunk.length;
      if (bytes > 16384) return res.status(413).end('Too large');
      chunks.push(chunk);
    }
    req.body=Buffer.concat(chunks).toString();
    return enquiry(req,res);
  }
  let filename;
  try {
    filename=resolve(base,'.'+decodeURIComponent(path));
    if (!filename.startsWith(base) && filename !== resolve(base)) return res.status(400).end('Invalid path');
    if (statSync(filename).isDirectory()) {
      if (!path.endsWith('/')) {
        res.setHeader('Location',path+'/');
        return res.status(308).end();
      }
      filename=join(filename,'index.html');
      statSync(filename);
    }
  } catch {
    res.statusCode=404;
    filename=join(base,'404.html');
  }
  res.setHeader('Content-Type',contentTypes[extname(filename)]||'application/octet-stream');
  if (req.method==='HEAD') return res.end();
  const file = createReadStream(filename);
  if (/\bgzip\b/.test(String(req.headers['accept-encoding'] || '')) && /\.(html|css|js|svg|xml|json|txt)$/.test(filename)) {
    res.setHeader('Content-Encoding','gzip');
    res.setHeader('Vary','Accept-Encoding');
    file.pipe(createGzip()).pipe(res);
  } else file.pipe(res);
}).listen(Number(process.env.PORT || 4173),'0.0.0.0',() => console.log('217 Direct preview is ready'));
