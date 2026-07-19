const form = document.getElementById("generate-form");
const generateBtn = document.getElementById("generate-btn");
const statusEl = document.getElementById("status");
const resultEl = document.getElementById("result");
const previewEl = document.getElementById("preview");
const titleEl = document.getElementById("title");
const descriptionEl = document.getElementById("description");
const keywordsEl = document.getElementById("keywords");
const nichesEl = document.getElementById("niches");
const canvaBtn = document.getElementById("canva-btn");
const printfulBtn = document.getElementById("printful-btn");
const canvaHint = document.getElementById("canva-connect-hint");
const actionStatus = document.getElementById("action-status");

let current = null;

function renderChips(container, items) {
  container.innerHTML = "";
  for (const item of items) {
    const li = document.createElement("li");
    li.textContent = item;
    container.appendChild(li);
  }
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  generateBtn.disabled = true;
  statusEl.textContent = "Generuję grafikę i opis... (może potrwać do minuty)";
  resultEl.hidden = true;
  actionStatus.textContent = "";

  const topic = document.getElementById("topic").value.trim();
  const style = document.getElementById("style").value.trim();
  const audience = document.getElementById("audience").value.trim();

  try {
    const res = await fetch("/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ topic, style, audience }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Nieznany błąd generowania.");

    current = data;
    previewEl.src = data.imageDataUrl;
    titleEl.textContent = data.title;
    descriptionEl.textContent = data.description;
    renderChips(keywordsEl, data.keywords || []);
    renderChips(nichesEl, data.niches || []);
    resultEl.hidden = false;
    statusEl.textContent = "";

    const statusRes = await fetch("/api/canva/status");
    const statusData = await statusRes.json();
    canvaHint.hidden = statusData.connected;
  } catch (err) {
    statusEl.textContent = `Błąd: ${err.message}`;
  } finally {
    generateBtn.disabled = false;
  }
});

canvaBtn.addEventListener("click", async () => {
  if (!current) return;
  canvaBtn.disabled = true;
  actionStatus.textContent = "Wysyłam do Canva...";
  try {
    const res = await fetch("/api/canva/autofill", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ imageId: current.imageId, title: current.title }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Błąd Canva.");
    actionStatus.innerHTML = `Gotowe! <a href="${data.editUrl}" target="_blank" rel="noopener">Otwórz design w Canva</a>`;
  } catch (err) {
    actionStatus.textContent = `Błąd Canva: ${err.message}`;
  } finally {
    canvaBtn.disabled = false;
  }
});

printfulBtn.addEventListener("click", async () => {
  if (!current) return;
  printfulBtn.disabled = true;
  actionStatus.textContent = "Publikuję w Printful...";
  try {
    const res = await fetch("/api/printful/create-product", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        imageId: current.imageId,
        title: current.title,
        description: current.description,
      }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Błąd Printful.");
    actionStatus.innerHTML = `Produkt utworzony w Printful (ID ${data.syncProductId}). <a href="${data.dashboardUrl}" target="_blank" rel="noopener">Otwórz panel Printful</a>`;
  } catch (err) {
    actionStatus.textContent = `Błąd Printful: ${err.message}`;
  } finally {
    printfulBtn.disabled = false;
  }
});
