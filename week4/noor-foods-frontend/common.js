const API_URL = "http://127.0.0.1:8000";

/* ---------------- Formatting helpers ---------------- */

function formatPrice(text) {
  return `Rs ${Number(text).toLocaleString("en-PK", { maximumFractionDigits: 2 })}`;
}

function formatDate(value) {
  return new Date(value).toLocaleString("en-PK", {
    day: "numeric",
    month: "short",
    year: "numeric",
    hour: "numeric",
    minute: "2-digit",
  });
}

// Anything typed by a user (product names, category names...) goes through
// this before it is put into innerHTML, so it can't inject HTML.
function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (char) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  })[char]);
}

function errorText(body) {
  if (body && typeof body.detail === "string") {
    return body.detail;
  }
  if (body && Array.isArray(body.detail)) {
    return body.detail.map((error) => error.msg).join(". ");
  }
  return "Something went wrong.";
}

/* ---------------- API helpers ---------------- */

// fetch() wrapper: sends/reads JSON and throws an Error with a
// human-friendly message when the request fails.
async function api(path, options = {}) {
  let response;
  try {
    response = await fetch(`${API_URL}${path}`, {
      ...options,
      headers: options.body ? { "Content-Type": "application/json" } : undefined,
    });
  } catch {
    throw new Error("Couldn't reach the shop's system. Is the API running?");
  }

  let body = null;
  if (response.status !== 204) {
    try {
      body = await response.json();
    } catch {
      body = null;
    }
  }

  if (!response.ok) {
    throw new Error(body ? errorText(body) : `The API answered ${response.status}`);
  }
  return body;
}

// The API returns at most 100 rows per request, so page through with offset.
async function fetchAll(path, params = new URLSearchParams()) {
  const pageSize = 100;
  const rows = [];
  for (let page = 0; page < 20; page++) {
    params.set("limit", pageSize);
    params.set("offset", page * pageSize);
    const batch = await api(`${path}?${params}`);
    rows.push(...batch);
    if (batch.length < pageSize) break;
  }
  return rows;
}

/* ---------------- Icons (inline SVG, Heroicons outline style) ---------------- */

const ICON_PATHS = {
  search: "m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.607 10.607Z",
  plus: "M12 4.5v15m7.5-7.5h-15",
  pencil: "m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Zm0 0L19.5 7.125",
  trash: "m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0",
  x: "M6 18 18 6M6 6l12 12",
  check: "m4.5 12.75 6 6 9-13.5",
  alert: "M12 9v3.75m9-.75a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9 3.75h.008v.008H12v-.008Z",
  box: "m20.25 7.5-.625 10.632a2.25 2.25 0 0 1-2.247 2.118H6.622a2.25 2.25 0 0 1-2.247-2.118L3.75 7.5M10 11.25h4M3.375 7.5h17.25c.621 0 1.125-.504 1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125Z",
  tag: "M9.568 3H5.25A2.25 2.25 0 0 0 3 5.25v4.318c0 .597.237 1.17.659 1.591l9.581 9.581c.699.699 1.78.872 2.607.33a18.095 18.095 0 0 0 5.223-5.223c.542-.827.369-1.908-.33-2.607L11.16 3.66A2.25 2.25 0 0 0 9.568 3Z M6 6h.008v.008H6V6Z",
  receipt: "M9 14.25l6-6m4.5-3.493V21.75l-3.75-1.5-3.75 1.5-3.75-1.5-3.75 1.5V4.757c0-1.108.806-2.057 1.907-2.185a48.507 48.507 0 0 1 11.186 0c1.1.128 1.907 1.077 1.907 2.185ZM9.75 9h.008v.008H9.75V9Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm4.125 4.5h.008v.008h-.008V13.5Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z",
  chevron: "m19.5 8.25-7.5 7.5-7.5-7.5",
  arrow: "M13.5 4.5 21 12m0 0-7.5 7.5M21 12H3",
  truck: "M8.25 18.75a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m3 0h6m-9 0H3.375a1.125 1.125 0 0 1-1.125-1.125V14.25m17.25 4.5a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m3 0h1.125c.621 0 1.129-.504 1.09-1.124a17.902 17.902 0 0 0-3.213-9.193 2.056 2.056 0 0 0-1.58-.86H14.25M16.5 18.75h-2.25m0-11.177v-.958c0-.568-.422-1.048-.987-1.106a48.554 48.554 0 0 0-10.026 0 1.106 1.106 0 0 0-.987 1.106v7.635m12-6.677v6.677m0 4.5v-4.5m0 0h-12",
  clock: "M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z",
};

function icon(name, classes = "size-5") {
  return `<svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.75" stroke="currentColor" class="${classes}" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="${ICON_PATHS[name]}"/></svg>`;
}

// Fill any <span data-icon="name" data-icon-class="..."></span> in the HTML.
function renderStaticIcons() {
  document.querySelectorAll("[data-icon]").forEach((el) => {
    el.outerHTML = icon(el.dataset.icon, el.dataset.iconClass || "size-5");
  });
}

/* ---------------- Category colours ---------------- */

// Full class strings (not built from pieces) so Tailwind can see them.
const CATEGORY_COLORS = [
  { tile: "bg-emerald-100 text-emerald-700", badge: "bg-emerald-50 text-emerald-700 ring-emerald-600/20" },
  { tile: "bg-amber-100 text-amber-700", badge: "bg-amber-50 text-amber-700 ring-amber-600/20" },
  { tile: "bg-sky-100 text-sky-700", badge: "bg-sky-50 text-sky-700 ring-sky-600/20" },
  { tile: "bg-rose-100 text-rose-700", badge: "bg-rose-50 text-rose-700 ring-rose-600/20" },
  { tile: "bg-violet-100 text-violet-700", badge: "bg-violet-50 text-violet-700 ring-violet-600/20" },
  { tile: "bg-lime-100 text-lime-700", badge: "bg-lime-50 text-lime-700 ring-lime-600/20" },
  { tile: "bg-orange-100 text-orange-700", badge: "bg-orange-50 text-orange-700 ring-orange-600/20" },
  { tile: "bg-teal-100 text-teal-700", badge: "bg-teal-50 text-teal-700 ring-teal-600/20" },
];

function categoryColor(categoryId) {
  return CATEGORY_COLORS[(Number(categoryId) || 0) % CATEGORY_COLORS.length];
}

/* ---------------- Toast notifications ---------------- */

function toast(message, type = "success") {
  let container = document.querySelector("#toast-container");
  if (!container) {
    container = document.createElement("div");
    container.id = "toast-container";
    container.setAttribute("aria-live", "polite");
    container.className =
      "pointer-events-none fixed inset-x-0 bottom-0 z-50 flex flex-col items-center gap-2 p-4 sm:items-end sm:p-6";
    document.body.append(container);
  }

  const styles = {
    success: { icon: "check", ring: "text-emerald-600 bg-emerald-50" },
    error: { icon: "alert", ring: "text-red-600 bg-red-50" },
    info: { icon: "clock", ring: "text-sky-600 bg-sky-50" },
  }[type];

  const el = document.createElement("div");
  el.className =
    "toast pointer-events-auto flex w-full max-w-sm items-start gap-3 rounded-2xl bg-white p-4 shadow-lg ring-1 ring-stone-900/5";
  el.innerHTML = `
    <span class="grid size-8 shrink-0 place-items-center rounded-full ${styles.ring}">${icon(styles.icon, "size-4")}</span>
    <p class="flex-1 pt-1 text-sm text-stone-700">${escapeHtml(message)}</p>
    <button type="button" class="icon-btn -m-1 size-8" aria-label="Dismiss">${icon("x", "size-4")}</button>
  `;
  container.append(el);

  const remove = () => {
    el.classList.add("leaving");
    setTimeout(() => el.remove(), 200);
  };
  el.querySelector("button").addEventListener("click", remove);
  setTimeout(remove, type === "error" ? 7000 : 4000);
}

/* ---------------- Confirm dialog (replaces window.confirm) ---------------- */

function confirmDialog({ title, message, confirmText = "Delete" }) {
  return new Promise((resolve) => {
    const dialog = document.createElement("dialog");
    dialog.className = "w-[calc(100%-2rem)] max-w-md rounded-2xl bg-white p-0 shadow-2xl";
    dialog.innerHTML = `
      <div class="flex gap-4 p-6">
        <span class="grid size-11 shrink-0 place-items-center rounded-full bg-red-50 text-red-600">${icon("alert", "size-6")}</span>
        <div>
          <h2 class="text-lg font-semibold text-stone-900">${escapeHtml(title)}</h2>
          <p class="mt-1 text-sm text-stone-600">${escapeHtml(message)}</p>
        </div>
      </div>
      <div class="flex justify-end gap-2 rounded-b-2xl bg-stone-50 px-6 py-4">
        <button type="button" class="btn btn-secondary" data-answer="no">Cancel</button>
        <button type="button" class="btn btn-danger" data-answer="yes">${escapeHtml(confirmText)}</button>
      </div>
    `;
    document.body.append(dialog);

    let answer = false;
    dialog.addEventListener("click", (event) => {
      const button = event.target.closest("[data-answer]");
      if (button) {
        answer = button.dataset.answer === "yes";
        dialog.close();
      } else if (event.target === dialog) {
        dialog.close(); // clicked the backdrop
      }
    });
    dialog.addEventListener("close", () => {
      dialog.remove();
      resolve(answer);
    });
    dialog.showModal();
    dialog.querySelector("[data-answer='no']").focus();
  });
}

// Close any page dialog by clicking its backdrop.
function closeOnBackdrop(dialog) {
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
}

/* ---------------- Button loading state ---------------- */

async function withLoading(button, loadingText, task) {
  const original = button.innerHTML;
  button.disabled = true;
  button.innerHTML = `<svg class="size-4 animate-spin" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="3" class="opacity-25"/><path d="M22 12a10 10 0 0 0-10-10" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>${escapeHtml(loadingText)}`;
  try {
    return await task();
  } finally {
    button.disabled = false;
    button.innerHTML = original;
  }
}

/* ---------------- Page setup ---------------- */

document.addEventListener("DOMContentLoaded", () => {
  const page = document.body.dataset.page;
  document.querySelectorAll(`[data-nav="${page}"]`).forEach((el) => {
    el.setAttribute("aria-current", "page");
  });
  const year = document.querySelector("#year");
  if (year) year.textContent = new Date().getFullYear();
});

renderStaticIcons();
