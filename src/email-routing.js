export const recipient = 'info@217direct.co.uk';
export const defaultSender = '217 Direct Website <website@217direct.co.uk>';

export function copyRecipient() {
  const address = process.env.RESEND_CC?.trim();
  if (!address) return;
  if (address.length <= 254 && /^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(address) &&
    address.toLowerCase() !== recipient) return address;
  console.warn('217 Direct skipped an invalid or duplicate RESEND_CC setting');
}
