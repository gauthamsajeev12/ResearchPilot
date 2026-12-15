const form = document.querySelector("#research-form");
const queryInput = document.querySelector("#query");
const submitButton = document.querySelector("#submit-button");
const statusMessage = document.querySelector("#status");
const resultsSection = document.querySelector("#results");

function renderProse(element, text) {
  element.replaceChildren();
  let paragraphLines = [];
  const flushParagraph = () => {
    if (paragraphLines.length === 0) return;
    const paragraph = document.createElement("p");
    paragraph.textContent = paragraphLines.join(" ");
    element.append(paragraph);
    paragraphLines = [];
  };

  for (const line of text.split("\n")) {
    const heading = line.match(/^#{1,3}\s+(.+)/);
    if (heading) {
      flushParagraph();
      const title = document.createElement("h3");
      title.textContent = heading[1];
      element.append(title);
    } else if (line.trim()) {
      paragraphLines.push(line.trim());
    } else {
      flushParagraph();
    }
  }
  flushParagraph();
}

function setStatus(message, isError = false) {
  statusMessage.textContent = message;
  statusMessage.classList.toggle("error", isError);
  statusMessage.hidden = false;
}

function renderResults(data) {
  document.querySelector("#result-query").textContent = data.query;
  document.querySelector("#plan-list").replaceChildren(
    ...data.plan.map((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      return li;
    }),
  );
  renderProse(document.querySelector("#summary"), data.summary);
  renderProse(document.querySelector("#report"), data.report);

  const badge = document.querySelector("#verification-badge");
  badge.textContent = data.verification.startsWith("PASS") ? "Source check passed" : "Review recommended";
  badge.classList.toggle("review", !data.verification.startsWith("PASS"));
  document.querySelector("#verification").textContent = data.verification;

  const sourceList = document.querySelector("#source-list");
  sourceList.replaceChildren(...data.sources.map((source, index) => {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = source.url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = `[${index + 1}] ${source.title}`;
    item.append(link);
    if (source.snippet) {
      const snippet = document.createElement("span");
      snippet.className = "source-snippet";
      snippet.textContent = source.snippet;
      item.append(snippet);
    }
    return item;
  }));
  document.querySelector("#source-count").textContent = `(${data.sources.length})`;
  resultsSection.hidden = false;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  submitButton.disabled = true;
  submitButton.querySelector("span:first-child").textContent = "Researching…";
  resultsSection.hidden = true;
  setStatus("Building your research brief. This can take a minute.");

  try {
    const response = await fetch("/api/research", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query: queryInput.value.trim() }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "The research request could not be completed.");
    }
    renderResults(data);
    statusMessage.hidden = true;
  } catch (error) {
    setStatus(error.message || "A network error prevented the request from completing.", true);
  } finally {
    submitButton.disabled = false;
    submitButton.querySelector("span:first-child").textContent = "Research";
  }
});
