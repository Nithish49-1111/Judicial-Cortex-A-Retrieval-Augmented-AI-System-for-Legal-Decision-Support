/* ═══════════════════════════════════════════════════════
   LAWYR — Judicial Cortex UI Logic
   Vanilla JS — no dependencies
   ═══════════════════════════════════════════════════════ */

(function () {
    "use strict";

    // ── DOM refs ──────────────────────────────────────────
    const chatArea        = document.getElementById("chat-area");
    const welcomeScreen   = document.getElementById("welcome-screen");
    const messagesEl      = document.getElementById("messages");
    const typingIndicator = document.getElementById("typing-indicator");
    const queryInput      = document.getElementById("query-input");
    const sendBtn         = document.getElementById("send-btn");
    const dbCount         = document.getElementById("db-count");
    const btnLawyer       = document.getElementById("btn-lawyer");
    const btnCitizen      = document.getElementById("btn-citizen");
    const exampleQueriesEl= document.getElementById("example-queries");
    const welcomeSubtitle = document.getElementById("welcome-subtitle");
    const webSearchToggle = document.getElementById("web-search-toggle");

    // Upload panel refs
    const uploadToggle    = document.getElementById("upload-toggle");
    const uploadPanel     = document.getElementById("upload-panel");
    const uploadClose     = document.getElementById("upload-close");
    const dropZone        = document.getElementById("drop-zone");
    const fileInput       = document.getElementById("file-input");
    const fileQueue       = document.getElementById("file-queue");
    const uploadBtn       = document.getElementById("upload-btn");
    const uploadResults   = document.getElementById("upload-results");
    const existingFilesList = document.getElementById("existing-files-list");

    // ── State ─────────────────────────────────────────────
    let currentMode = "lawyer";
    let isLoading   = false;
    let messages    = [];
    let queuedFiles = []; // File objects waiting to be uploaded
    let webSearchEnabled = true; // External sources toggle

    // ── Example queries ───────────────────────────────────
    const EXAMPLES = {
        lawyer: [
            "What are the constitutional provisions for equality under Articles 14-16?",
            "Explain the scope of Article 21 and its judicial interpretations.",
            "What remedies are available under Article 32 for enforcement of fundamental rights?",
            "Describe the provisions regarding arrest and detention under Article 22.",
        ],
        citizen: [
            "What are my fundamental rights if I get arrested?",
            "Can my employer discriminate based on my caste or religion?",
            "How can I get free legal aid from the government?",
            "What is my right to education and which law protects it?",
        ],
    };

    const MODE_SUBTITLES = {
        lawyer: "Get structured legal analysis grounded in Indian law, with source citations and statutory references.",
        citizen: "Get plain-language guidance about your legal rights, remedies, and the steps you can take.",
    };

    const PLACEHOLDERS = {
        lawyer: "Ask about constitutional provisions, case law, statutory references…",
        citizen: "Ask about your rights, legal procedures, remedies…",
    };

    // ── Source type config ─────────────────────────────────
    const SOURCE_ICONS = {
        local: "📄",
        tavily: "🌐",
        brave: "🌐",
        indian_kanoon: "⚖️",
        wikipedia: "📚",
    };

    const SOURCE_COLORS = {
        local: "var(--accent)",
        tavily: "#3B82F6",
        brave: "#3B82F6",
        indian_kanoon: "#10B981",
        wikipedia: "#8B5CF6",
    };

    // ── Init ──────────────────────────────────────────────
    function init() {
        fetchStatus();
        renderExamples();
        bindEvents();
        queryInput.focus();
    }

    // ── Fetch DB status ───────────────────────────────────
    async function fetchStatus() {
        try {
            const res = await fetch("/api/status");
            const data = await res.json();
            dbCount.textContent = data.chunk_count ?? 0;
            renderExistingFiles(data.files || []);
        } catch {
            dbCount.textContent = "?";
        }
    }

    // ── Render existing files in upload panel ─────────────
    function renderExistingFiles(files) {
        if (!files.length) {
            existingFilesList.innerHTML = '<p class="muted-text">No documents ingested yet.</p>';
            return;
        }
        existingFilesList.innerHTML = files.map(f => `
            <div class="existing-file">
                <svg class="ef-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>
                <span class="ef-name">${escapeHtml(f.name)}</span>
                <span class="ef-size">${formatFileSize(f.size)}</span>
            </div>
        `).join("");
    }

    // ── Render example queries ────────────────────────────
    function renderExamples() {
        const queries = EXAMPLES[currentMode];
        exampleQueriesEl.innerHTML = "";
        queries.forEach(q => {
            const btn = document.createElement("button");
            btn.className = "example-query";
            btn.innerHTML = `
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="9 18 15 12 9 6"/>
                </svg>
                <span>${q}</span>
            `;
            btn.addEventListener("click", () => sendMessage(q));
            exampleQueriesEl.appendChild(btn);
        });
        welcomeSubtitle.textContent = MODE_SUBTITLES[currentMode];
    }

    // ── Event bindings ────────────────────────────────────
    function bindEvents() {
        // Send button
        sendBtn.addEventListener("click", () => {
            const q = queryInput.value.trim();
            if (q && !isLoading) sendMessage(q);
        });

        // Textarea: auto-resize, enable/disable send, Enter to send
        queryInput.addEventListener("input", () => {
            autoResize();
            toggleSendBtn();
        });

        queryInput.addEventListener("keydown", (e) => {
            if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                const q = queryInput.value.trim();
                if (q && !isLoading) sendMessage(q);
            }
        });

        // Mode switches
        btnLawyer.addEventListener("click", () => switchMode("lawyer"));
        btnCitizen.addEventListener("click", () => switchMode("citizen"));

        // Web search toggle
        webSearchToggle.addEventListener("click", toggleWebSearch);

        // ── Upload panel events ───────────────────────────
        uploadToggle.addEventListener("click", toggleUploadPanel);
        uploadClose.addEventListener("click", closeUploadPanel);
        uploadPanel.addEventListener("click", (e) => {
            if (e.target === uploadPanel) closeUploadPanel();
        });

        // Drop zone
        dropZone.addEventListener("click", () => fileInput.click());
        dropZone.addEventListener("dragover", (e) => {
            e.preventDefault();
            dropZone.classList.add("drag-over");
        });
        dropZone.addEventListener("dragleave", () => {
            dropZone.classList.remove("drag-over");
        });
        dropZone.addEventListener("drop", (e) => {
            e.preventDefault();
            dropZone.classList.remove("drag-over");
            addFilesToQueue(e.dataTransfer.files);
        });

        fileInput.addEventListener("change", () => {
            addFilesToQueue(fileInput.files);
            fileInput.value = ""; // reset so same file can be re-added
        });

        uploadBtn.addEventListener("click", uploadFiles);
    }

    // ── Web Search Toggle ─────────────────────────────────
    function toggleWebSearch() {
        webSearchEnabled = !webSearchEnabled;
        webSearchToggle.classList.toggle("active", webSearchEnabled);
        webSearchToggle.title = webSearchEnabled
            ? "External sources ON — click to disable"
            : "External sources OFF — click to enable";
    }

    // ── Upload Panel Toggle ───────────────────────────────
    function toggleUploadPanel() {
        if (uploadPanel.classList.contains("hidden")) {
            openUploadPanel();
        } else {
            closeUploadPanel();
        }
    }

    function openUploadPanel() {
        uploadPanel.classList.remove("hidden");
        uploadToggle.classList.add("active");
        fetchStatus(); // refresh file list
    }

    function closeUploadPanel() {
        uploadPanel.classList.add("hidden");
        uploadToggle.classList.remove("active");
    }

    // ── File Queue Management ─────────────────────────────
    function addFilesToQueue(fileList) {
        const allowedExts = [".pdf", ".txt", ".json"];
        for (const f of fileList) {
            const ext = "." + f.name.split(".").pop().toLowerCase();
            if (!allowedExts.includes(ext)) continue;
            // Avoid duplicates
            if (queuedFiles.some(q => q.name === f.name && q.size === f.size)) continue;
            queuedFiles.push(f);
        }
        renderFileQueue();
    }

    function removeFromQueue(index) {
        queuedFiles.splice(index, 1);
        renderFileQueue();
    }

    function renderFileQueue() {
        if (!queuedFiles.length) {
            fileQueue.classList.add("hidden");
            uploadBtn.classList.add("hidden");
            return;
        }

        fileQueue.classList.remove("hidden");
        uploadBtn.classList.remove("hidden");

        fileQueue.innerHTML = queuedFiles.map((f, i) => `
            <div class="file-queue-item">
                <svg class="fq-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>
                <span class="fq-name">${escapeHtml(f.name)}</span>
                <span class="fq-size">${formatFileSize(f.size)}</span>
                <button class="fq-remove" data-index="${i}" title="Remove">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
                </button>
            </div>
        `).join("");

        // Bind remove buttons
        fileQueue.querySelectorAll(".fq-remove").forEach(btn => {
            btn.addEventListener("click", (e) => {
                e.stopPropagation();
                removeFromQueue(parseInt(btn.dataset.index));
            });
        });
    }

    // ── Upload Files ──────────────────────────────────────
    async function uploadFiles() {
        if (!queuedFiles.length) return;

        uploadBtn.disabled = true;
        uploadBtn.classList.add("uploading");
        uploadBtn.innerHTML = `
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="spin"><path d="M21 12a9 9 0 1 1-6.219-8.56"/></svg>
            Ingesting…
        `;

        const formData = new FormData();
        for (const f of queuedFiles) {
            formData.append("files", f);
        }

        try {
            const res = await fetch("/api/upload", {
                method: "POST",
                body: formData,
            });
            const data = await res.json();

            if (!res.ok) {
                throw new Error(data.error || "Upload failed.");
            }

            // Show results
            uploadResults.classList.remove("hidden");
            uploadResults.innerHTML = data.results.map(r => {
                if (r.status === "ingested") {
                    return `<div class="upload-result-item success">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>
                        <strong>${escapeHtml(r.name)}</strong> — ${r.chunks} chunks ingested
                    </div>`;
                } else if (r.status === "error") {
                    return `<div class="upload-result-item error">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>
                        <strong>${escapeHtml(r.name)}</strong> — ${escapeHtml(r.reason)}
                    </div>`;
                } else {
                    return `<div class="upload-result-item skipped">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
                        <strong>${escapeHtml(r.name)}</strong> — ${escapeHtml(r.reason)}
                    </div>`;
                }
            }).join("");

            // Update DB count
            dbCount.textContent = data.collection_count;

            // Clear queue
            queuedFiles = [];
            renderFileQueue();

            // Refresh file list
            fetchStatus();

        } catch (err) {
            uploadResults.classList.remove("hidden");
            uploadResults.innerHTML = `<div class="upload-result-item error">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>
                ${escapeHtml(err.message)}
            </div>`;
        } finally {
            uploadBtn.disabled = false;
            uploadBtn.classList.remove("uploading");
            uploadBtn.innerHTML = `
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
                Ingest Documents
            `;
        }
    }

    // ── Auto-resize textarea ──────────────────────────────
    function autoResize() {
        queryInput.style.height = "auto";
        queryInput.style.height = Math.min(queryInput.scrollHeight, 120) + "px";
    }

    // ── Toggle send button state ──────────────────────────
    function toggleSendBtn() {
        const hasText = queryInput.value.trim().length > 0;
        sendBtn.classList.toggle("active", hasText && !isLoading);
        sendBtn.disabled = !hasText || isLoading;
    }

    // ── Switch mode ───────────────────────────────────────
    function switchMode(mode) {
        if (mode === currentMode) return;
        currentMode = mode;

        btnLawyer.classList.toggle("active", mode === "lawyer");
        btnCitizen.classList.toggle("active", mode === "citizen");

        queryInput.placeholder = PLACEHOLDERS[mode];

        // Update welcome screen if visible
        if (messages.length === 0) {
            renderExamples();
        }
    }

    // ── Send message ──────────────────────────────────────
    async function sendMessage(question) {
        if (isLoading) return;

        // Close upload panel if open
        closeUploadPanel();

        // Hide welcome, show messages
        if (messages.length === 0) {
            welcomeScreen.classList.add("hidden");
            messagesEl.classList.remove("hidden");
        }

        // Add user message
        messages.push({ role: "user", text: question });
        appendUserMessage(question);

        // Clear input
        queryInput.value = "";
        queryInput.style.height = "auto";
        toggleSendBtn();

        // Show typing indicator
        isLoading = true;
        toggleSendBtn();
        typingIndicator.classList.remove("hidden");
        scrollToBottom();

        try {
            const res = await fetch("/api/query", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    question,
                    mode: currentMode,
                    web_search: webSearchEnabled,
                }),
            });

            const data = await res.json();

            if (!res.ok) {
                throw new Error(data.error || "Something went wrong.");
            }

            // Add AI message
            const aiMsg = {
                role: "ai",
                text: data.answer,
                sources: data.sources || [],
                web_references: data.web_references || [],
                similar_cases: data.similar_cases || [],
                legal_concepts: data.legal_concepts || [],
                citations: data.citations || [],
                mode: data.mode,
                model: data.model,
            };
            messages.push(aiMsg);
            appendAIMessage(aiMsg);

        } catch (err) {
            appendErrorMessage(err.message);
        } finally {
            isLoading = false;
            typingIndicator.classList.add("hidden");
            toggleSendBtn();
            queryInput.focus();
            scrollToBottom();
        }
    }

    // ── Render user message ───────────────────────────────
    function appendUserMessage(text) {
        const div = document.createElement("div");
        div.className = "msg-user";
        div.innerHTML = `<div class="msg-bubble">${escapeHtml(text)}</div>`;
        messagesEl.appendChild(div);
        scrollToBottom();
    }

    // ── Render AI message ─────────────────────────────────
    function appendAIMessage(msg) {
        const div = document.createElement("div");
        div.className = "msg-ai";

        // Build citations footnotes HTML
        let citationsHtml = "";
        if (msg.citations && msg.citations.length > 0) {
            const citationItems = msg.citations.map(c => {
                const icon = guessCitationIcon(c.label);
                const color = guessCitationColor(c.label);
                return `<div class="citation-item" id="cite-${c.number}" style="--cite-color: ${color}">
                    <span class="citation-num">[${c.number}]</span>
                    <span class="citation-icon">${icon}</span>
                    <span class="citation-label">${escapeHtml(c.label)}</span>
                </div>`;
            }).join("");

            citationsHtml = `
                <div class="citations-section">
                    <button class="citations-toggle" onclick="toggleSection(this)">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
                        ${msg.citations.length} citation${msg.citations.length > 1 ? "s" : ""}
                    </button>
                    <div class="citations-list">
                        ${citationItems}
                    </div>
                </div>
            `;
        }

        // Build local sources HTML
        let sourcesHtml = "";
        if (msg.sources && msg.sources.length > 0) {
            const sourceCards = msg.sources.map(s => `
                <div class="source-card">
                    <svg class="source-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>
                    <span class="source-name">${escapeHtml(s.source)}</span>
                    <span class="source-page">p. ${s.page}</span>
                    <span class="source-relevance">${Math.round(s.relevance * 100)}%</span>
                </div>
            `).join("");

            sourcesHtml = `
                <button class="sources-toggle" onclick="toggleSection(this)">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
                    ${msg.sources.length} local source${msg.sources.length > 1 ? "s" : ""}
                </button>
                <div class="sources-list">
                    ${sourceCards}
                </div>
            `;
        }

        // Build similar cases HTML
        let casesHtml = "";
        if (msg.similar_cases && msg.similar_cases.length > 0) {
            const caseCards = msg.similar_cases.map(c => {
                const courtBadge = c.court
                    ? `<span class="case-court-badge">${escapeHtml(c.court)}</span>`
                    : "";
                const dateBadge = c.date
                    ? `<span class="case-date-badge">${escapeHtml(c.date)}</span>`
                    : "";
                return `
                    <a href="${escapeHtml(c.url)}" target="_blank" rel="noopener" class="case-card">
                        <div class="case-card-header">
                            <span class="case-icon">⚖️</span>
                            <span class="case-title">${escapeHtml(c.title)}</span>
                        </div>
                        <div class="case-card-meta">
                            ${courtBadge}${dateBadge}
                        </div>
                        <p class="case-snippet">${escapeHtml(c.snippet)}</p>
                        <span class="case-link">View on Indian Kanoon →</span>
                    </a>
                `;
            }).join("");

            casesHtml = `
                <div class="cases-section">
                    <h4 class="ref-section-title">
                        <span class="ref-section-icon">⚖️</span>
                        Similar Cases
                    </h4>
                    <div class="cases-grid">${caseCards}</div>
                </div>
            `;
        }

        // Build web references HTML
        let webRefsHtml = "";
        if (msg.web_references && msg.web_references.length > 0) {
            const refCards = msg.web_references.map(r => `
                <a href="${escapeHtml(r.url)}" target="_blank" rel="noopener" class="ref-card">
                    <div class="ref-card-header">
                        <span class="ref-card-icon">🌐</span>
                        <span class="ref-card-title">${escapeHtml(r.title)}</span>
                    </div>
                    <p class="ref-card-snippet">${escapeHtml(r.snippet)}</p>
                    <span class="ref-card-link">Open →</span>
                </a>
            `).join("");

            webRefsHtml = `
                <div class="web-refs-section">
                    <h4 class="ref-section-title">
                        <span class="ref-section-icon">🌐</span>
                        Web References
                    </h4>
                    <div class="ref-cards-scroll">${refCards}</div>
                </div>
            `;
        }

        // Build legal concepts HTML
        let conceptsHtml = "";
        if (msg.legal_concepts && msg.legal_concepts.length > 0) {
            const conceptCards = msg.legal_concepts.map(c => `
                <a href="${escapeHtml(c.url)}" target="_blank" rel="noopener" class="concept-card">
                    <div class="concept-card-header">
                        <span class="concept-icon">📚</span>
                        <span class="concept-title">${escapeHtml(c.title)}</span>
                    </div>
                    <p class="concept-snippet">${escapeHtml(c.snippet)}</p>
                    <span class="concept-link">Read more →</span>
                </a>
            `).join("");

            conceptsHtml = `
                <div class="concepts-section">
                    <h4 class="ref-section-title">
                        <span class="ref-section-icon">📚</span>
                        Legal Concepts
                    </h4>
                    <div class="concepts-grid">${conceptCards}</div>
                </div>
            `;
        }

        div.innerHTML = `
            <div class="msg-ai-avatar">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
            </div>
            <div class="msg-ai-content">
                <div class="msg-bubble">${formatAnswer(msg.text)}</div>
                ${citationsHtml}
                ${sourcesHtml}
                ${casesHtml}
                ${webRefsHtml}
                ${conceptsHtml}
                <div class="msg-meta">
                    <span class="msg-mode-badge">${msg.mode} mode</span>
                    <span>${msg.model}</span>
                    ${webSearchEnabled ? '<span class="msg-web-badge">🌐 Web Sources</span>' : ''}
                </div>
            </div>
        `;

        messagesEl.appendChild(div);
        scrollToBottom();
    }

    // ── Render error message ──────────────────────────────
    function appendErrorMessage(text) {
        const div = document.createElement("div");
        div.className = "msg-ai";
        div.innerHTML = `
            <div class="msg-ai-avatar" style="border-color: #FECACA;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#C0392B" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>
            </div>
            <div class="msg-ai-content">
                <div class="msg-bubble error-bubble">${escapeHtml(text)}</div>
            </div>
        `;
        messagesEl.appendChild(div);
        scrollToBottom();
    }

    // ── Toggle sections (citations, sources) ──────────────
    window.toggleSection = function (btn) {
        btn.classList.toggle("expanded");
        const list = btn.nextElementSibling;
        list.classList.toggle("open");
    };

    // Keep backward compat
    window.toggleSources = window.toggleSection;

    // ── Helpers ───────────────────────────────────────────
    function escapeHtml(text) {
        const d = document.createElement("div");
        d.textContent = text;
        return d.innerHTML;
    }

    function formatAnswer(text) {
        // Minimal formatting: preserve newlines, bold **text**, inline citations
        let html = escapeHtml(text);
        html = html.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");
        html = html.replace(/\n/g, "<br>");

        // Convert [1], [2] etc. into clickable citation badges
        html = html.replace(/\[(\d+)\]/g, (match, num) => {
            return `<a href="#cite-${num}" class="cite-badge" onclick="highlightCitation(${num})">[${num}]</a>`;
        });

        return html;
    }

    // Highlight a citation when clicked
    window.highlightCitation = function (num) {
        const el = document.getElementById(`cite-${num}`);
        if (!el) return;

        // Make sure the citations section is open
        const section = el.closest(".citations-list");
        if (section && !section.classList.contains("open")) {
            section.classList.add("open");
            const toggle = section.previousElementSibling;
            if (toggle) toggle.classList.add("expanded");
        }

        // Scroll and highlight
        el.scrollIntoView({ behavior: "smooth", block: "center" });
        el.classList.add("highlight");
        setTimeout(() => el.classList.remove("highlight"), 2000);
    };

    function guessCitationIcon(label) {
        const lower = label.toLowerCase();
        if (lower.includes("wikipedia") || lower.includes("concept")) return "📚";
        if (lower.includes("kanoon") || lower.includes("v.") || lower.includes("vs") || lower.includes("court") || lower.includes("case")) return "⚖️";
        if (lower.includes("http") || lower.includes("www") || lower.includes(".com") || lower.includes(".org")) return "🌐";
        return "📄";
    }

    function guessCitationColor(label) {
        const lower = label.toLowerCase();
        if (lower.includes("wikipedia") || lower.includes("concept")) return "#8B5CF6";
        if (lower.includes("kanoon") || lower.includes("v.") || lower.includes("vs") || lower.includes("court") || lower.includes("case")) return "#10B981";
        if (lower.includes("http") || lower.includes("www") || lower.includes(".com") || lower.includes(".org")) return "#3B82F6";
        return "var(--accent)";
    }

    function formatFileSize(bytes) {
        if (bytes < 1024) return bytes + " B";
        if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + " KB";
        return (bytes / (1024 * 1024)).toFixed(1) + " MB";
    }

    function scrollToBottom() {
        requestAnimationFrame(() => {
            chatArea.scrollTop = chatArea.scrollHeight;
        });
    }

    // ── Boot ──────────────────────────────────────────────
    init();
})();
