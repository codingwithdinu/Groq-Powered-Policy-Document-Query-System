/* =========================================================
   PolicyPilot — frontend logic
   Backend runs separately as a FastAPI API.
   Set API_BASE to your backend URL if it differs.
   ========================================================= */

// Backend API base URL (change if your backend runs elsewhere).
const API_BASE = window.API_BASE || "http://localhost:8000/api";

/* ---------- Elements ---------- */
const dropzone = document.getElementById("dropzone");
const fileInput = document.getElementById("fileInput");
const uploadBtn = document.getElementById("uploadBtn");
const uploadStatus = document.getElementById("uploadStatus");
const chatMessages = document.getElementById("chatMessages");
const queryForm = document.getElementById("queryForm");
const queryInput = document.getElementById("queryInput");
const sendBtn = document.getElementById("sendBtn");
const clearChat = document.getElementById("clearChat");
const navToggle = document.getElementById("navToggle");
const navLinks = document.getElementById("navLinks");

let selectedFile = null;

/* ---------- Navbar (mobile) ---------- */
if (navToggle) {
  navToggle.addEventListener("click", () => navLinks.classList.toggle("open"));
}

/* ---------- Upload ---------- */
dropzone.addEventListener("click", () => fileInput.click());

dropzone.addEventListener("dragover", (e) => {
  e.preventDefault();
  dropzone.classList.add("dragover");
});

dropzone.addEventListener("dragleave", () => dropzone.classList.remove("dragover"));

dropzone.addEventListener("drop", (e) => {
  e.preventDefault();
  dropzone.classList.remove("dragover");
  if (e.dataTransfer.files.length) {
    selectedFile = e.dataTransfer.files[0];
    showUploadStatus(`Selected: ${selectedFile.name}`, "");
  }
});

fileInput.addEventListener("change", () => {
  if (fileInput.files.length) {
    selectedFile = fileInput.files[0];
    showUploadStatus(`Selected: ${selectedFile.name}`, "");
  }
});

uploadBtn.addEventListener("click", uploadFile);

function showUploadStatus(msg, type = "") {
  uploadStatus.textContent = msg;
  uploadStatus.className = "upload-status " + type;
}

async function uploadFile() {
  if (!selectedFile) {
    showUploadStatus("Please choose a file first.", "error");
    return;
  }

  const formData = new FormData();
  formData.append("file", selectedFile);

  uploadBtn.disabled = true;
  showUploadStatus("Uploading & indexing… (this can take a few seconds)", "");

  try {
    const res = await fetch(`${API_BASE}/upload`, {
      method: "POST",
      body: formData,
    });
    const result = await res.json();

    if (!res.ok) {
      throw new Error(result.detail || "Upload failed");
    }

    showUploadStatus(`✓ ${result.message}`, "success");
    selectedFile = null;
    fileInput.value = "";
    addMessage("assistant", `✅ ${result.message} You can now ask me questions.`);
  } catch (err) {
    console.error("Upload error:", err);
    showUploadStatus("Failed to upload. " + err.message, "error");
  } finally {
    uploadBtn.disabled = false;
  }
}

/* ---------- Chat ---------- */
queryForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const query = queryInput.value.trim();
  if (!query) return;

  addMessage("user", query);
  queryInput.value = "";
  sendBtn.disabled = true;

  const typingEl = addTypingIndicator();

  try {
    const res = await fetch(`${API_BASE}/query`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query }),
    });
    const data = await res.json();

    if (!res.ok) {
      throw new Error(data.detail || "Query failed");
    }

    typingEl.remove();
    addMessage("assistant", data.answer || "No response received.", data.clauses);
  } catch (err) {
    console.error("Query error:", err);
    typingEl.remove();
    addMessage("assistant", "⚠️ Error while processing your query: " + err.message);
  } finally {
    sendBtn.disabled = false;
    queryInput.focus();
  }
});

clearChat.addEventListener("click", () => {
  chatMessages.innerHTML = "";
  addMessage(
    "assistant",
    "👋 Chat cleared. Ask me anything about your uploaded policy."
  );
});

function addMessage(role, text, clauses = []) {
  const wrapper = document.createElement("div");
  wrapper.className = "message " + role;

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  wrapper.appendChild(bubble);

  if (clauses && clauses.length) {
    const details = document.createElement("details");
    details.className = "sources";
    const summary = document.createElement("summary");
    summary.textContent = `📎 Source clauses (${clauses.length})`;
    details.appendChild(summary);

    clauses.slice(0, 3).forEach((c) => {
      const q = document.createElement("blockquote");
      q.textContent = `${c.source}: ${c.text.slice(0, 220)}…`;
      details.appendChild(q);
    });

    bubble.appendChild(details);
  }

  chatMessages.appendChild(wrapper);
  chatMessages.scrollTop = chatMessages.scrollHeight;
  return wrapper;
}

function addTypingIndicator() {
  const wrapper = document.createElement("div");
  wrapper.className = "message assistant";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.innerHTML =
    '<div class="typing"><span></span><span></span><span></span></div>';
  wrapper.appendChild(bubble);
  chatMessages.appendChild(wrapper);
  chatMessages.scrollTop = chatMessages.scrollHeight;
  return wrapper;
}
