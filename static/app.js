const button = document.getElementById("summarizeBtn");
const input = document.getElementById("documentInput");
const lengthSelect = document.getElementById("lengthSelect");
const summaryText = document.getElementById("summaryText");
const takeawaysList = document.getElementById("takeawaysList");
const statusText = document.getElementById("statusText");
const charCounter = document.getElementById("charCounter");
const spinner = document.getElementById("spinner");
const themeToggle = document.getElementById("themeToggle");

function setBusyState(isBusy) {
  button.disabled = isBusy;
  spinner.classList.toggle("hidden", !isBusy);
  button.querySelector(".button-text").textContent = isBusy ? "Summarizing..." : "Summarize";
}

function renderTakeaways(items) {
  takeawaysList.innerHTML = "";
  items.forEach((item) => {
    const li = document.createElement("li");
    li.textContent = item;
    takeawaysList.appendChild(li);
  });
}

function updateCharCounter() {
  const count = input.value.length;
  charCounter.textContent = `${count.toLocaleString()} characters`;
}

function applyTheme(theme) {
  document.body.classList.toggle("dark-mode", theme === "dark");
  themeToggle.textContent = theme === "dark" ? "Light Mode" : "Dark Mode";
  localStorage.setItem("summarizer-theme", theme);
}

button.addEventListener("click", async () => {
  const text = input.value.trim();

  summaryText.textContent = "";
  takeawaysList.innerHTML = "";

  if (!text) {
    summaryText.textContent = "Please paste a document before summarizing.";
    statusText.textContent = "Waiting for input";
    input.focus();
    return;
  }

  setBusyState(true);
  statusText.textContent = "Summarizing...";

  try {
    const res = await fetch("/api/summarize", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        text,
        length: lengthSelect.value
      })
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Unable to summarize document.");

    summaryText.textContent = data.summary;
    renderTakeaways(data.takeaways);

    const modeLabel = data.demo_mode
      ? "Demo mode (no API key): simulated summary"
      : "AI mode";

    statusText.textContent = `Done · ${data.character_count} characters processed · ${modeLabel}`;
  } catch (error) {
    summaryText.textContent = `Error: ${error.message}`;
    takeawaysList.innerHTML = "";
    statusText.textContent = "Error";
  } finally {
    setBusyState(false);
  }
});

input.addEventListener("input", updateCharCounter);

themeToggle.addEventListener("click", () => {
  const nextTheme = document.body.classList.contains("dark-mode") ? "light" : "dark";
  applyTheme(nextTheme);
});

const savedTheme = localStorage.getItem("summarizer-theme") || "light";
applyTheme(savedTheme);
updateCharCounter();
