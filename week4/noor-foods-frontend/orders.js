const ORDER_STATUSES = [
  "pending",
  "confirmed",
  "out_for_delivery",
  "delivered",
  "cancelled",
];

// Label + colours for each status (full class strings so Tailwind sees them).
const STATUS_META = {
  pending: { label: "Pending", pill: "bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20", icon: "bg-amber-50 text-amber-600" },
  confirmed: { label: "Confirmed", pill: "bg-sky-50 text-sky-700 ring-1 ring-inset ring-sky-600/20", icon: "bg-sky-50 text-sky-600" },
  out_for_delivery: { label: "Out for delivery", pill: "bg-violet-50 text-violet-700 ring-1 ring-inset ring-violet-600/20", icon: "bg-violet-50 text-violet-600" },
  delivered: { label: "Delivered", pill: "bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20", icon: "bg-emerald-50 text-emerald-600" },
  cancelled: { label: "Cancelled", pill: "bg-stone-100 text-stone-600 ring-1 ring-inset ring-stone-500/20", icon: "bg-stone-100 text-stone-500" },
};

// How many orders to fetch per page, and where to start.
// Change these defaults here, or use the Limit / Offset boxes on the page.
const DEFAULT_LIMIT = 20;
const DEFAULT_OFFSET = 0;
const MAX_LIMIT = 100; // the API refuses limit > 100

let pageOrders = [];            // only the orders on the current page
let pageLimit = DEFAULT_LIMIT;
let pageOffset = DEFAULT_OFFSET;
let hasNextPage = false;
let products = [];
let activeStatus = "all";
const openOrders = new Set();   // order ids whose details are expanded
const orderDetails = {};        // order id -> detail from GET /orders/{id}

const orderList = document.querySelector("#order-list");
const orderSearch = document.querySelector("#order-search");
const limitInput = document.querySelector("#page-limit");
const offsetInput = document.querySelector("#page-offset");
const prevBtn = document.querySelector("#page-prev");
const nextBtn = document.querySelector("#page-next");
const pageInfo = document.querySelector("#page-info");

/* ======================================================================
   Status tabs (filtering happens on the server with ?status=)
   ====================================================================== */

function renderTabs() {
  const tabs = [["all", "All"], ...ORDER_STATUSES.map((s) => [s, STATUS_META[s].label])];
  document.querySelector("#status-tabs").innerHTML = tabs
    .map(([value, label]) => {
      const active = value === activeStatus;
      return `
        <button type="button" role="tab" aria-selected="${active}" data-status="${value}"
          class="shrink-0 cursor-pointer rounded-full px-3 py-1.5 text-sm font-medium whitespace-nowrap transition ${
            active ? "bg-stone-900 text-white" : "text-stone-600 hover:bg-stone-200/60"
          }">${label}</button>`;
    })
    .join("");
}

document.querySelector("#status-tabs").addEventListener("click", (event) => {
  const tab = event.target.closest("[data-status]");
  if (!tab) return;
  activeStatus = tab.dataset.status;
  pageOffset = 0; // a new filter starts from the first page
  renderTabs();
  loadOrders();
});

orderSearch.addEventListener("input", renderOrders);

/* ======================================================================
   Pagination
   ====================================================================== */

function clampInt(value, min, max, fallback) {
  const n = Math.floor(Number(value));
  if (!Number.isFinite(n)) return fallback;
  return Math.min(max, Math.max(min, n));
}

function renderPager() {
  limitInput.value = pageLimit;
  offsetInput.value = pageOffset;
  prevBtn.disabled = pageOffset === 0;
  nextBtn.disabled = !hasNextPage;

  if (pageOrders.length === 0) {
    pageInfo.textContent = pageOffset > 0 ? `No orders after offset ${pageOffset}` : "No orders";
  } else {
    const first = pageOffset + 1;
    const last = pageOffset + pageOrders.length;
    pageInfo.innerHTML = `Showing <span class="font-semibold text-stone-900">${first}–${last}</span>${
      activeStatus === "all" ? "" : ` · ${STATUS_META[activeStatus].label}`
    }`;
  }
}

limitInput.addEventListener("change", () => {
  pageLimit = clampInt(limitInput.value, 1, MAX_LIMIT, DEFAULT_LIMIT);
  loadOrders();
});
offsetInput.addEventListener("change", () => {
  pageOffset = clampInt(offsetInput.value, 0, Number.MAX_SAFE_INTEGER, 0);
  loadOrders();
});
// Pressing Enter in either box applies it right away.
[limitInput, offsetInput].forEach((input) =>
  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") input.dispatchEvent(new Event("change"));
  }),
);
prevBtn.addEventListener("click", () => {
  pageOffset = Math.max(0, pageOffset - pageLimit);
  loadOrders();
});
nextBtn.addEventListener("click", () => {
  pageOffset += pageLimit;
  loadOrders();
});

/* ======================================================================
   Order list
   ====================================================================== */

function statusSelect(order) {
  const options = ORDER_STATUSES.map(
    (s) => `<option value="${s}" ${s === order.status ? "selected" : ""}>${STATUS_META[s].label}</option>`,
  ).join("");
  return `
    <select class="order-status-select pill-select ${STATUS_META[order.status].pill}" aria-label="Status of order ${order.order_id}">
      ${options}
    </select>`;
}

function detailsHtml(orderId) {
  const detail = orderDetails[orderId];
  if (!detail) {
    return `<div class="space-y-2"><div class="skeleton h-4 w-2/3"></div><div class="skeleton h-4 w-1/2"></div></div>`;
  }
  if (detail.error) {
    return `<p class="text-sm text-red-600">${escapeHtml(detail.error)}</p>`;
  }

  const rows = detail.items
    .map(
      (item) => `
      <li class="flex items-start justify-between gap-3 py-2">
        <div class="min-w-0">
          <p class="break-words text-stone-800">${escapeHtml(item.product_name)}</p>
          <p class="text-xs text-stone-500">${item.quantity} × ${formatPrice(item.unit_price)}</p>
        </div>
        <p class="shrink-0 font-medium whitespace-nowrap text-stone-900">${formatPrice(item.line_total)}</p>
      </li>`,
    )
    .join("");
  const grandTotal = Number(detail.items_total) + Number(detail.delivery_fee);

  return `
    <ul class="divide-y divide-stone-100 text-sm">${rows}</ul>
    <dl class="mt-2 space-y-1 border-t border-stone-200 pt-3 text-sm">
      <div class="flex justify-between gap-3 text-stone-600"><dt>Items</dt><dd class="whitespace-nowrap">${formatPrice(detail.items_total)}</dd></div>
      <div class="flex justify-between gap-3 text-stone-600"><dt>Delivery fee</dt><dd class="whitespace-nowrap">${formatPrice(detail.delivery_fee)}</dd></div>
      <div class="flex justify-between gap-3 font-semibold text-stone-900"><dt>Grand total</dt><dd class="whitespace-nowrap">${formatPrice(grandTotal)}</dd></div>
      ${detail.delivered_at ? `<div class="flex justify-between gap-3 text-stone-500"><dt>Delivered</dt><dd>${formatDate(detail.delivered_at)}</dd></div>` : ""}
    </dl>`;
}

// The row uses container queries (@container / @xl:): it lays itself out
// based on its OWN width, so it never squeezes or cuts off text, whether
// it sits next to the form on a wide screen or full width on a phone.
function orderRow(order) {
  const meta = STATUS_META[order.status];
  const open = openOrders.has(order.order_id);

  return `
    <li class="@container overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm transition hover:shadow-md" data-order-id="${order.order_id}">
      <div class="flex flex-col gap-3 p-4 @xl:flex-row @xl:items-center @xl:gap-4">
        <div class="flex min-w-0 flex-1 items-start gap-3 @xl:items-center">
          <span class="grid size-11 shrink-0 place-items-center rounded-xl ${meta.icon}">${icon(order.status === "out_for_delivery" ? "truck" : "receipt", "size-5")}</span>
          <div class="min-w-0 flex-1">
            <p class="font-semibold break-words text-stone-900">
              ${escapeHtml(order.customer_name)}
              <span class="font-normal whitespace-nowrap text-stone-400">· #${order.order_id}</span>
            </p>
            <p class="flex flex-wrap gap-x-2 text-sm text-stone-500">
              <span class="whitespace-nowrap">${formatDate(order.ordered_at)}</span>
              <span class="whitespace-nowrap">· ${formatPrice(order.delivery_fee)} delivery</span>
            </p>
          </div>
        </div>
        <div class="flex items-center justify-between gap-2 pl-14 @xl:shrink-0 @xl:justify-end @xl:pl-0">
          ${statusSelect(order)}
          <div class="flex items-center gap-1">
            <button type="button" data-action="toggle" class="icon-btn" aria-expanded="${open}" aria-label="Show items" title="Show items">
              <span class="transition ${open ? "rotate-180" : ""}">${icon("chevron", "size-4")}</span>
            </button>
            <button type="button" data-action="delete" class="icon-btn danger" aria-label="Delete order ${order.order_id}" title="Delete order">${icon("trash", "size-4")}</button>
          </div>
        </div>
      </div>
      <div class="order-details border-t border-stone-100 bg-stone-50/60 px-4 py-4 ${open ? "" : "hidden"}">
        ${open ? detailsHtml(order.order_id) : ""}
      </div>
    </li>
  `;
}

function emptyState(title, text) {
  return `
    <li class="flex flex-col items-center rounded-2xl border-2 border-dashed border-stone-200 bg-white px-6 py-14 text-center">
      <span class="grid size-14 place-items-center rounded-full bg-stone-100 text-stone-400">${icon("receipt", "size-7")}</span>
      <h3 class="mt-4 text-lg font-semibold text-stone-900">${title}</h3>
      <p class="mt-1 max-w-sm text-sm text-stone-500">${text}</p>
    </li>`;
}

function renderOrders() {
  const query = orderSearch.value.trim().toLowerCase().replace(/^#/, "");
  const visible = pageOrders.filter((order) =>
    !query ||
    order.customer_name.toLowerCase().includes(query) ||
    String(order.order_id) === query,
  );

  if (pageOrders.length === 0) {
    orderList.innerHTML = pageOffset > 0
      ? emptyState("No more orders", "You've gone past the last order. Go back a page or lower the offset.")
      : emptyState("No orders", activeStatus === "all" ? "Orders you place will show up here." : "No orders with this status.");
  } else if (visible.length === 0) {
    orderList.innerHTML = emptyState("No matching orders on this page", "Search only looks at the orders on this page.");
  } else {
    orderList.innerHTML = visible.map(orderRow).join("");
  }
  renderPager();
}

let loadRequestId = 0;

async function loadOrders() {
  const requestId = ++loadRequestId; // ignore answers from older, slower requests
  orderList.classList.add("opacity-50");
  prevBtn.disabled = nextBtn.disabled = true;

  // Ask for one extra row: if it comes back, there is a next page.
  const params = new URLSearchParams({ limit: Math.min(pageLimit + 1, MAX_LIMIT), offset: pageOffset });
  if (activeStatus !== "all") params.set("status", activeStatus);

  try {
    let rows = await api(`/orders?${params}`);
    if (requestId !== loadRequestId) return;
    if (pageLimit < MAX_LIMIT) {
      hasNextPage = rows.length > pageLimit;
      rows = rows.slice(0, pageLimit);
    } else {
      hasNextPage = rows.length === MAX_LIMIT;
    }
    pageOrders = rows;
    renderOrders();
  } catch (error) {
    if (requestId !== loadRequestId) return;
    pageOrders = [];
    orderList.innerHTML = emptyState("Couldn't load orders", escapeHtml(error.message));
    pageInfo.textContent = "—";
  } finally {
    if (requestId === loadRequestId) orderList.classList.remove("opacity-50");
  }
}

async function loadOrderDetail(orderId) {
  try {
    orderDetails[orderId] = await api(`/orders/${orderId}`);
  } catch (error) {
    orderDetails[orderId] = { error: `Couldn't load items: ${error.message}` };
  }
  const box = orderList.querySelector(`[data-order-id="${orderId}"] .order-details`);
  if (box && openOrders.has(orderId)) box.innerHTML = detailsHtml(orderId);
}

/* ---------------- Status change ---------------- */

orderList.addEventListener("change", async (event) => {
  if (!event.target.classList.contains("order-status-select")) return;
  const select = event.target;
  const orderId = Number(select.closest("[data-order-id]").dataset.orderId);
  const newStatus = select.value;
  select.disabled = true;

  try {
    const updated = await api(`/orders/${orderId}`, {
      method: "PATCH",
      body: JSON.stringify({ status: newStatus }),
    });
    orderDetails[orderId] = updated; // PATCH returns the full detail
    toast(`Order #${orderId} is now “${STATUS_META[newStatus].label}”.`);

    if (activeStatus !== "all" && newStatus !== activeStatus) {
      loadOrders(); // it left this tab: refetch so the page stays full
      return;
    }
    const index = pageOrders.findIndex((o) => o.order_id === orderId);
    pageOrders[index] = { ...pageOrders[index], ...updated };
  } catch (error) {
    toast(`Couldn't update order #${orderId}: ${error.message}`, "error");
  }
  renderOrders(); // also resets the select if the update failed
});

/* ---------------- Expand / delete ---------------- */

orderList.addEventListener("click", async (event) => {
  const button = event.target.closest("[data-action]");
  if (!button) return;
  const orderId = Number(button.closest("[data-order-id]").dataset.orderId);

  if (button.dataset.action === "toggle") {
    if (openOrders.has(orderId)) {
      openOrders.delete(orderId);
    } else {
      openOrders.add(orderId);
      if (!orderDetails[orderId] || orderDetails[orderId].error) {
        delete orderDetails[orderId];
        loadOrderDetail(orderId);
      }
    }
    renderOrders();
  }

  if (button.dataset.action === "delete") {
    const ok = await confirmDialog({
      title: `Delete order #${orderId}?`,
      message: "The order will be removed and its items' stock will be restored.",
      confirmText: "Delete order",
    });
    if (!ok) return;
    try {
      await api(`/orders/${orderId}`, { method: "DELETE" });
      openOrders.delete(orderId);
      delete orderDetails[orderId];
      loadOrders();   // refetch so the next order moves up into this page
      loadProducts(); // stock went back up
      toast(`Deleted order #${orderId}.`);
    } catch (error) {
      toast(`Couldn't delete order: ${error.message}`, "error");
    }
  }
});

/* ======================================================================
   New order form
   ====================================================================== */

const orderForm = document.querySelector("#order-form");
const orderItems = document.querySelector("#order-items");
const orderMessage = document.querySelector("#order-message");
const orderSubmit = document.querySelector("#order-submit");

function productOptions(selectedId = "") {
  const sellable = products.filter((p) => !p.is_discontinued);
  return (
    `<option value="">Choose a product…</option>` +
    sellable
      .map((p) => {
        const out = p.stock_quantity === 0;
        return `<option value="${p.product_id}" ${out ? "disabled" : ""} ${String(p.product_id) === String(selectedId) ? "selected" : ""}>
          ${escapeHtml(p.name)} — ${formatPrice(p.unit_price)}${out ? " (out of stock)" : ""}
        </option>`;
      })
      .join("")
  );
}

function itemRowHtml() {
  return `
    <div class="order-item flex gap-2">
      <select name="product_id" required class="input min-w-0 flex-1 text-sm" aria-label="Product">${productOptions()}</select>
      <input type="number" name="quantity" min="1" max="50" value="1" required class="input w-20 text-sm" aria-label="Quantity">
      <button type="button" data-action="remove-item" class="icon-btn danger mt-1 shrink-0" aria-label="Remove item">${icon("x", "size-4")}</button>
    </div>`;
}

function addItemRow() {
  orderItems.insertAdjacentHTML("beforeend", itemRowHtml());
  updateItemRows();
}

// Only allow removing a row when there is more than one, and refresh totals.
function updateItemRows() {
  const rows = orderItems.querySelectorAll(".order-item");
  rows.forEach((row) => {
    row.querySelector("[data-action='remove-item']").classList.toggle("invisible", rows.length === 1);
  });

  let subtotal = 0;
  rows.forEach((row) => {
    const product = products.find((p) => String(p.product_id) === row.querySelector("select").value);
    const quantity = Number(row.querySelector("input").value) || 0;
    if (product) {
      subtotal += Number(product.unit_price) * quantity;
      row.querySelector("input").max = Math.min(50, product.stock_quantity);
    }
  });
  document.querySelector("#order-subtotal").textContent = formatPrice(subtotal);
}

document.querySelector("#add-item-btn").addEventListener("click", addItemRow);
orderItems.addEventListener("input", updateItemRows);
orderItems.addEventListener("change", updateItemRows);
orderItems.addEventListener("click", (event) => {
  const button = event.target.closest("[data-action='remove-item']");
  if (!button) return;
  button.closest(".order-item").remove();
  updateItemRows();
});

function resetOrderForm() {
  orderForm.reset();
  orderItems.innerHTML = "";
  addItemRow();
}

async function loadProducts() {
  try {
    products = await fetchAll("/products");
    products.sort((a, b) => a.name.localeCompare(b.name));
    // Refresh the pickers, keeping whatever is already chosen.
    orderItems.querySelectorAll("select").forEach((select) => {
      select.innerHTML = productOptions(select.value);
    });
    updateItemRows();
  } catch (error) {
    toast(`Couldn't load products for the order form. ${error.message}`, "error");
  }
}

orderForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  orderMessage.classList.add("hidden");

  // Merge rows that picked the same product.
  const quantities = {};
  orderItems.querySelectorAll(".order-item").forEach((row) => {
    const id = Number(row.querySelector("select").value);
    quantities[id] = (quantities[id] || 0) + Number(row.querySelector("input").value);
  });
  const order = {
    items: Object.entries(quantities).map(([product_id, quantity]) => ({
      product_id: Number(product_id),
      quantity,
    })),
  };
  const customerId = orderForm.customer_id.value;

  await withLoading(orderSubmit, "Placing order…", async () => {
    try {
      const body = await api(`/customers/${customerId}/orders`, {
        method: "POST",
        body: JSON.stringify(order),
      });
      toast(
        `Order #${body.order_id} placed for ${body.customer_name}. ` +
          `Total ${formatPrice(body.items_total)} + ${formatPrice(body.delivery_fee)} delivery.`,
      );
      orderDetails[body.order_id] = body;
      resetOrderForm();
      activeStatus = "all";
      pageOffset = 0;
      renderTabs();
      loadOrders();
      loadProducts(); // stock went down
    } catch (error) {
      orderMessage.textContent = `Order not placed: ${error.message}`;
      orderMessage.classList.remove("hidden");
    }
  });
});

/* ======================================================================
   Boot
   ====================================================================== */

orderList.innerHTML = `
  <li class="flex items-center gap-4 rounded-2xl border border-stone-200 bg-white p-4">
    <div class="skeleton size-11 rounded-xl"></div>
    <div class="flex-1"><div class="skeleton h-4 w-1/2"></div><div class="skeleton mt-2 h-3 w-1/3"></div></div>
    <div class="skeleton h-7 w-28 rounded-full"></div>
  </li>`.repeat(4);

resetOrderForm();
renderTabs();
renderPager();
loadProducts();
loadOrders();
