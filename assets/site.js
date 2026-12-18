(function () {
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".site-nav");

  function closeNav() {
    if (!nav || !toggle) return;
    nav.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.setAttribute("aria-label", "Open menu");
  }

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) closeNav();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeNav();
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 1200) closeNav();
    });
  }

  var navLinks = Array.prototype.slice.call(document.querySelectorAll(".nav-link"));
  var sections = navLinks.map(function (link) {
    return document.querySelector(link.getAttribute("href"));
  }).filter(Boolean);

  function spy() {
    if (!sections.length) return;
    var mark = Math.min(190, window.innerHeight * 0.3);
    var currentId = "";
    sections.forEach(function (section) {
      if (section.getBoundingClientRect().top <= mark) currentId = section.id;
    });
    navLinks.forEach(function (link) {
      if (currentId && link.getAttribute("href") === "#" + currentId) {
        link.setAttribute("aria-current", "true");
      } else {
        link.removeAttribute("aria-current");
      }
    });
  }

  spy();
  window.addEventListener("scroll", spy, { passive: true });

  var form = document.querySelector("#discovery-form");
  if (!form) return;

  var confirmation = document.querySelector("#form-confirmation");
  var confirmationTitle = document.querySelector("#confirmation-title");
  var confirmationCopy = document.querySelector("#confirmation-copy");
  var confirmationNext = document.querySelector("#confirmation-next");
  var confirmationEmail = document.querySelector("#confirmation-email");
  var resetButton = document.querySelector("#confirmation-reset");
  var alertBox = document.querySelector("#form-alert");
  var submitButton = form.querySelector("[type='submit']");

  var rules = [
    {
      id: "name",
      message: "Enter your name.",
      test: function (value) { return value.trim().length >= 2 && value.trim().length <= 120; }
    },
    {
      id: "work-email",
      message: "Enter a valid work email.",
      test: function (value) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value.trim()) && value.trim().length <= 160; }
    },
    {
      id: "organization",
      message: "Enter your organization.",
      test: function (value) { return value.trim().length >= 2 && value.trim().length <= 160; }
    },
    {
      id: "sector",
      message: "Select a sector.",
      test: function (value) { return ["Corporate", "School", "Healthcare", "Other"].indexOf(value) !== -1; }
    },
    {
      id: "team-size",
      message: "Select a team size.",
      test: function (value) { return value.trim().length > 0; }
    },
    {
      id: "preferred-times",
      message: "Share a few days or times that work.",
      test: function (value) { return value.trim().length >= 3 && value.trim().length <= 200; }
    },
    {
      id: "message",
      message: "Keep the message under 2000 characters.",
      test: function (value) { return value.trim().length <= 2000; }
    }
  ];

  function fieldNode(id) {
    return document.getElementById(id);
  }

  function clearErrors() {
    alertBox.hidden = true;
    alertBox.textContent = "";
    rules.forEach(function (rule) {
      var input = fieldNode(rule.id);
      var error = document.getElementById(rule.id + "-error");
      if (!input || !error) return;
      input.setAttribute("aria-invalid", "false");
      input.closest(".field").classList.remove("is-invalid");
      error.hidden = true;
      error.textContent = "";
    });
  }

  function showError(rule) {
    var input = fieldNode(rule.id);
    var error = document.getElementById(rule.id + "-error");
    input.setAttribute("aria-invalid", "true");
    input.closest(".field").classList.add("is-invalid");
    error.hidden = false;
    error.textContent = rule.message;
  }

  function readData() {
    return {
      source: "va-discovery-call",
      name: fieldNode("name").value.trim(),
      workEmail: fieldNode("work-email").value.trim(),
      organization: fieldNode("organization").value.trim(),
      sector: fieldNode("sector").value,
      teamSize: fieldNode("team-size").value,
      preferredDaysTimes: fieldNode("preferred-times").value.trim(),
      message: fieldNode("message").value.trim(),
      submittedAt: new Date().toISOString(),
      page: window.location.href
    };
  }

  function webhookUrl() {
    var meta = document.querySelector('meta[name="shs-booking-webhook"]');
    var candidates = [
      window.SHS_BOOKING_WEBHOOK_URL,
      window.VITE_BOOKING_WEBHOOK_URL,
      window.NEXT_PUBLIC_BOOKING_WEBHOOK_URL,
      meta && meta.content
    ];
    for (var i = 0; i < candidates.length; i += 1) {
      if (typeof candidates[i] === "string" && candidates[i].trim()) return candidates[i].trim();
    }
    return "";
  }

  function webhookState(url) {
    if (!url) return "missing";
    try {
      var parsed = new URL(url);
      if (parsed.username || parsed.password) return "bad";
      if (parsed.protocol === "https:") return "ok";
      var local = parsed.hostname === "localhost" || parsed.hostname === "127.0.0.1";
      if (parsed.protocol === "http:" && local) return "ok";
      return "bad";
    } catch (error) {
      return "bad";
    }
  }

  function mailtoHref(data) {
    var body = [
      "Free 30-minute discovery call request",
      "",
      "Name: " + data.name,
      "Work email: " + data.workEmail,
      "Organization: " + data.organization,
      "Sector: " + data.sector,
      "Team size: " + data.teamSize,
      "Preferred days/times: " + data.preferredDaysTimes,
      "Message: " + (data.message || "")
    ].join("\n");
    return "mailto:info@socialhealthsystems.com?subject=" +
      encodeURIComponent("Free 30-minute discovery call") +
      "&body=" + encodeURIComponent(body);
  }

  function fillSummary(data) {
    document.getElementById("summary-name").textContent = data.name;
    document.getElementById("summary-email").textContent = data.workEmail;
    document.getElementById("summary-organization").textContent = data.organization;
    document.getElementById("summary-sector").textContent = data.sector;
    document.getElementById("summary-team").textContent = data.teamSize;
    document.getElementById("summary-times").textContent = data.preferredDaysTimes;
    document.getElementById("summary-message").textContent = data.message || "—";
  }

  function showConfirmation(data, mode) {
    fillSummary(data);
    confirmationTitle.textContent = "Your free discovery call request is in.";
    confirmationEmail.href = mailtoHref(data);
    if (mode === "sent") {
      confirmationCopy.textContent = "Thank you, " + data.name + ". Your request is on its way. We will reply to " + data.workEmail + " to find a time for your free 30-minute discovery call.";
      confirmationNext.textContent = "Nothing else is required on this page.";
      confirmationEmail.hidden = true;
    } else {
      confirmationCopy.textContent = "Thank you, " + data.name + ". Your request for a free 30-minute discovery call with " + data.organization + " is ready on this page.";
      confirmationNext.textContent = "The booking webhook is not connected yet, so this preview did not send the request to a server. Email the team and we will reply to " + data.workEmail + ".";
      confirmationEmail.hidden = false;
    }
    form.hidden = true;
    confirmation.hidden = false;
    confirmation.focus();
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    clearErrors();

    var invalid = rules.filter(function (rule) {
      return !rule.test(fieldNode(rule.id).value);
    });

    if (invalid.length) {
      invalid.forEach(showError);
      alertBox.hidden = false;
      alertBox.textContent = "Check the highlighted fields and try again.";
      fieldNode(invalid[0].id).focus();
      return;
    }

    var honeypot = fieldNode("company-fax");
    var data = readData();
    if (honeypot && honeypot.value.trim()) {
      showConfirmation(data, "sent");
      return;
    }

    var url = webhookUrl();
    var state = webhookState(url);
    if (state === "missing") {
      showConfirmation(data, "local");
      return;
    }
    if (state === "bad") {
      alertBox.hidden = false;
      alertBox.textContent = "The booking webhook needs an https address before this form can send.";
      return;
    }

    var controller = new AbortController();
    var timer = window.setTimeout(function () { controller.abort(); }, 15000);
    submitButton.disabled = true;
    submitButton.textContent = "Sending…";

    fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Accept": "application/json"
      },
      body: JSON.stringify(data),
      signal: controller.signal
    }).then(function (response) {
      if (!response.ok) throw new Error("Request failed");
      showConfirmation(data, "sent");
    }).catch(function () {
      alertBox.hidden = false;
      alertBox.textContent = "We could not reach the booking webhook. You can email this request instead.";
      confirmationEmail.href = mailtoHref(data);
      var fallback = document.querySelector("#form-fallback");
      fallback.hidden = false;
      fallback.href = mailtoHref(data);
    }).finally(function () {
      window.clearTimeout(timer);
      submitButton.disabled = false;
      submitButton.textContent = "Book a Free 30-Minute Discovery Call";
    });
  });

  rules.forEach(function (rule) {
    fieldNode(rule.id).addEventListener("input", function () {
      if (fieldNode(rule.id).getAttribute("aria-invalid") === "true" && rule.test(fieldNode(rule.id).value)) {
        fieldNode(rule.id).setAttribute("aria-invalid", "false");
        fieldNode(rule.id).closest(".field").classList.remove("is-invalid");
        var error = document.getElementById(rule.id + "-error");
        error.hidden = true;
        error.textContent = "";
      }
    });
  });

  if (resetButton) {
    resetButton.addEventListener("click", function () {
      form.reset();
      clearErrors();
      document.querySelector("#form-fallback").hidden = true;
      confirmation.hidden = true;
      form.hidden = false;
      fieldNode("name").focus();
    });
  }
})();
