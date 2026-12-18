/* Vā discovery-call webhook.
   Paste the bot URL into `configured` when it is ready.
   You can also set any of these before this file loads:
   - window.SHS_BOOKING_WEBHOOK_URL
   - window.VITE_BOOKING_WEBHOOK_URL
   - window.NEXT_PUBLIC_BOOKING_WEBHOOK_URL
   Leave the string empty until then. Do not put a secret in this file.
*/
(function () {
  var configured = "";

  if (typeof window.SHS_BOOKING_WEBHOOK_URL !== "string" || !window.SHS_BOOKING_WEBHOOK_URL.trim()) {
    window.SHS_BOOKING_WEBHOOK_URL = configured;
  }
  if (window.VITE_BOOKING_WEBHOOK_URL == null) {
    window.VITE_BOOKING_WEBHOOK_URL = "";
  }
  if (window.NEXT_PUBLIC_BOOKING_WEBHOOK_URL == null) {
    window.NEXT_PUBLIC_BOOKING_WEBHOOK_URL = "";
  }
})();
