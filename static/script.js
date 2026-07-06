async function uploadPDF() {

    let fileInput = document.getElementById("pdfFile");

    let files = fileInput.files;

    if (files.length === 0) {

        alert("Please choose a PDF.");

        return;

    }

    let formData = new FormData();

    for (let i = 0; i < files.length; i++) {

        formData.append("files", files[i]);

    }

    let response = await fetch("/upload", {

        method: "POST",

        body: formData

    });

    let data = await response.json();

    let list = document.getElementById("document-list");

    list.innerHTML = "";

    data.files.forEach(file => {

        list.innerHTML += `
            <div class="document-card">

                <div>
                    📄 ${file}
                </div>

                <span class="status">
                    ✔ Indexed
                </span>

            </div>
        `;

    });

    alert(data.message);

}



async function sendMessage() {

    let input = document.getElementById("question");

    let question = input.value.trim();

    if (question === "")
        return;

    let chat = document.getElementById("chat-box");

    chat.innerHTML += `
        <div class="user">
            <span>${question}</span>
        </div>
    `;

    input.value = "";

    // Thinking message

    chat.innerHTML += `
        <div class="bot thinking" id="thinking">
            🤖 Copilot is thinking...
        </div>
    `;

    chat.scrollTop = chat.scrollHeight;

    let response = await fetch("/chat", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            question: question

        })

    });

    let data = await response.json();

    // Remove thinking message

    document.getElementById("thinking").remove();

    // Build Sources

    let sourcesHTML = "";

    if (data.sources && data.sources.length > 0) {

        sourcesHTML = `
            <div class="sources">

                <h4>📚 Sources</h4>

                ${data.sources.map(item => `

                    <div class="source-item">

                        <div class="source-name">

                            📄 ${item.source}

                        </div>

                        <div class="source-page">

                            Page ${item.page}

                        </div>

                    </div>

                `).join("")}

            </div>
        `;

    }

    chat.innerHTML += `
        <div class="bot">

            <span>${data.answer}</span>

            ${sourcesHTML}

        </div>
    `;

    chat.scrollTop = chat.scrollHeight;

}



document
    .getElementById("pdfFile")
    .addEventListener("change", function () {

        if (this.files.length === 0) {

            document.getElementById("file-name").innerText =
                "No file selected";

        }

        else if (this.files.length === 1) {

            document.getElementById("file-name").innerText =
                this.files[0].name;

        }

        else {

            document.getElementById("file-name").innerText =
                this.files.length + " files selected";

        }

    });