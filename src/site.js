const root = document.documentElement;
root.classList.add('js');

const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const header = document.querySelector('.site-header');
const mobileMenu = document.querySelector('.mobile-menu');
const desktopMenu = document.querySelector('.nav-main details');
const confirmationHeading = document.querySelector('#confirmation-title');
let scroll = null;
let navY = window.scrollY;
function updateHeader() {
  const y = window.scrollY;
  if (!reducedMotion.matches && !mobileMenu.open && !desktopMenu.open && !header.matches(':focus-within')) {
    if (y < 96 || y < navY - 6) header.classList.remove('is-away');
    if (y > 160 && y > navY + 6) header.classList.add('is-away');
  }
  if (Math.abs(y - navY) > 6) navY = y;
}
window.addEventListener('scroll', updateHeader, { passive: true });

function closeMenus() {
  mobileMenu.open = false;
  desktopMenu.open = false;
}
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  const open = mobileMenu.open ? mobileMenu : desktopMenu.open ? desktopMenu : null;
  if (open) {
    closeMenus();
    open.querySelector('summary').focus();
  }
});
document.addEventListener('click', event => {
  if (!event.target.closest('.site-header')) closeMenus();
});
mobileMenu.querySelectorAll('.mobile-nav > *').forEach((item, index) => item.style.setProperty('--index', index));
mobileMenu.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenus));
mobileMenu.addEventListener('toggle', () => {
  const modal = mobileMenu.open && getComputedStyle(mobileMenu).display !== 'none';
  for (const el of document.querySelectorAll('main,.site-footer,.mobile-bar,.cookie-banner')) el.inert = modal;
});
window.addEventListener('resize', () => {
  if (mobileMenu.open && getComputedStyle(mobileMenu).display === 'none') closeMenus();
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Tab' || !mobileMenu.open) return;
  const items = [...mobileMenu.querySelectorAll('a,summary')].filter(item => item.getClientRects().length);
  if (event.shiftKey && document.activeElement === items[0]) {
    event.preventDefault();
    items.at(-1)?.focus();
  } else if (!event.shiftKey && document.activeElement === items.at(-1)) {
    event.preventDefault();
    items[0]?.focus();
  }
});

function revealWords(heading) {
  heading.querySelectorAll('.word').forEach((word,index) => word.style.setProperty('--word', index));
}

function playMotion() {
  if (reducedMotion.matches) return;
  const hero = document.querySelector('.hero');
  if (hero) {
    const title = hero.querySelector('h1');
    title.style.setProperty('--start', '135ms');
    revealWords(title);
    hero.classList.add('motion', 'hero-motion');
  }
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        const item = entry.target;
        if (item.matches('h2')) revealWords(item);
        item.classList.add('motion');
        observer.unobserve(item);
      }
    }, { threshold: 0.15 });
    document.querySelectorAll('[data-motion]').forEach(item => observer.observe(item));
  }
}
function syncScroll() {
  if (scroll) {
    scroll.destroy();
    scroll = null;
  }
  if (reducedMotion.matches || confirmationHeading) {
    header.classList.remove('is-away');
  } else if (typeof window.Lenis === 'function') {
    scroll = new window.Lenis({ duration: 1.15, autoRaf: true, smoothWheel: true, anchors: false, easing: t => 1 - Math.pow(1 - t, 4) });
  }
}
syncScroll();
playMotion();
reducedMotion.addEventListener('change', syncScroll);
if (confirmationHeading && location.hash === '#enquiry-confirmation') {
  window.addEventListener('pageshow', event => {
    if (event.persisted) return;
    window.scrollTo(0, 0);
    confirmationHeading.focus({ preventScroll: true });
  }, { once: true });
}

for (const picker of document.querySelectorAll('[data-category-preview]')) {
  const preview = picker.querySelector('.category-preview');
  const rows = [...picker.querySelectorAll('[data-category]')];
  const frames = [...preview.querySelectorAll('[data-preview-frame]')];
  const tag = preview.querySelector('[data-preview-tag]');
  const copy = preview.querySelector('[data-preview-copy]');
  const cta = preview.querySelector('[data-preview-link]');
  let active = 0;
  function show(index) {
    if (active === index) return;
    active = index;
    rows.forEach((row, i) => row.dataset.active = String(i === index));
    frames.forEach((frame, i) => {
      frame.dataset.keyActive = String(i === index);
      frame.setAttribute('aria-hidden', String(i !== index));
    });
    const link = rows[index];
    tag.textContent = link.dataset.title;
    copy.textContent = link.dataset.previewCopy;
    cta.setAttribute('href', link.getAttribute('href'));
    cta.setAttribute('aria-label', 'Explore ' + link.dataset.title);
  }
  rows.forEach((row, i) => {
    row.addEventListener('pointerenter', () => show(i));
    row.addEventListener('focus', () => show(i));
  });
}

for (const button of document.querySelectorAll('[data-map]')) {
  button.hidden = false;
  button.addEventListener('click', () => {
    const frame = document.createElement('iframe');
    frame.title = 'Map of the 217 Direct business address';
    frame.src = button.dataset.map;
    frame.loading = 'lazy';
    frame.referrerPolicy = 'strict-origin-when-cross-origin';
    button.closest('.map-card').append(frame);
    button.hidden = true;
    frame.tabIndex = 0;
    frame.focus();
  }, { once: true });
}

const banner = document.querySelector('.cookie-banner');
const dialog = document.querySelector('.cookie-dialog');
const storageKey = '217-cookie-choice-v2';
const gaId = document.querySelector('meta[name="analytics-id"]')?.content;
let choice;
let dialogOpener;
let analyticsLoaded = false;

try { choice = localStorage.getItem(storageKey); } catch { choice = null; }
function startAnalytics() {
  if (!gaId || !/^G-[A-Z0-9]+$/.test(gaId) || choice !== 'accepted') return;
  window['ga-disable-' + gaId] = false;
  if (analyticsLoaded) return;
  analyticsLoaded = true;
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  gtag('js', new Date());
  gtag('config', gaId);
  const script = document.createElement('script');
  script.async = true;
  script.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(gaId);
  document.head.append(script);
}
function consentSpace() {
  const padding = banner.hidden ? 0 : banner.offsetHeight + 17;
  root.style.setProperty('--consent', padding + 'px');
}
function updateCookies(value) {
  choice = value;
  try { localStorage.setItem(storageKey, value); } catch { /* Preference works for this visit. */ }
  if (gaId && choice !== 'accepted') window['ga-disable-' + gaId] = true;
  banner.hidden = true;
  if (dialog.open) dialog.close();
  consentSpace();
  startAnalytics();
}
banner.hidden = choice === 'accepted' || choice === 'rejected';
consentSpace();
if ('ResizeObserver' in window) new ResizeObserver(consentSpace).observe(banner);
startAnalytics();
document.addEventListener('click', event => {
  const button = event.target.closest('[data-cookie]');
  if (!button) return;
  if (button.dataset.cookie === 'manage' && typeof dialog.showModal === 'function') {
    event.preventDefault();
    dialogOpener = button;
    dialog.showModal();
  } else if (['accepted', 'rejected'].includes(button.dataset.cookie)) {
    updateCookies(button.dataset.cookie);
    if (banner.contains(button)) document.querySelector('.site-header .brand').focus({ preventScroll: true });
  }
});
dialog.addEventListener('close', () => {
  if (dialogOpener && !dialogOpener.closest('[hidden]')) dialogOpener.focus({ preventScroll: true });
});

const forms = [...document.querySelectorAll('[data-enquiry]')];
if (forms.length) {
  fetch(forms[0].action, { headers: { Accept: 'application/json' }, cache: 'no-store' })
    .then(response => response.ok ? response.json() : null)
    .then(settings => {
      for (const form of forms) {
        const notice = form.querySelector('[data-form-unavailable]');
        notice.hidden = settings?.configured !== false;
      }
    })
    .catch(() => { /* A failed status check doesn't prevent submitting the form. */ });
}
for (const form of forms) {
  const result = form.querySelector('[data-form-result]');
  const submit = form.querySelector('button[type="submit"]');
  const submitLabel = submit.querySelector('[data-submit-label]');
  const idleLabel = submitLabel?.textContent;
  function setSending(sending) {
    submit.disabled = sending;
    if (submitLabel) submitLabel.textContent = sending ? 'Sending your enquiry…' : idleLabel;
    form.setAttribute('aria-busy', String(sending));
  }
  window.addEventListener('pageshow', event => {
    if (event.persisted) setSending(false);
  });
  const started = form.elements.namedItem('started');
  started.value = String(Date.now());
  const purpose = form.elements.namedItem('purpose');
  if (purpose && new URLSearchParams(location.search).get('intent') === 'price-list') purpose.value = 'price-list';
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (submit.disabled) return;
    for (const field of form.querySelectorAll('[aria-invalid]')) field.removeAttribute('aria-invalid');
    for (const error of form.querySelectorAll('.field-error')) error.textContent = '';
    result.hidden = true;
    setSending(true);
    try {
      const response = await fetch(form.action, {
        method: 'POST',
        headers: { Accept: 'application/json', 'Content-Type': 'application/json' },
        body: JSON.stringify(Object.fromEntries(new FormData(form)))
      });
      const report = await response.json();
      if (response.ok && report.ok) {
        location.assign(report.redirectUrl || '/thank-you/#enquiry-confirmation');
        return;
      }
      for (const [name, issue] of Object.entries(report.fields || {})) {
        const field = form.elements.namedItem(name);
        const detail = form.querySelector('[data-error-for="' + CSS.escape(name) + '"]');
        if (field && detail) {
          field.setAttribute('aria-invalid', 'true');
          detail.textContent = issue;
        }
      }
      result.textContent = report.message || 'We couldn’t send your enquiry. Please call 07346 814352.';
    } catch {
      result.textContent = 'We couldn’t confirm that your enquiry was sent. Please call 07346 814352.';
    }
    setSending(false);
    result.hidden = false;
    result.focus();
  });
}
