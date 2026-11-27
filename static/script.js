const messageBox = document.getElementById("message");
const counter = document.getElementById("counter");

messageBox.addEventListener("input", function () {
    counter.textContent = `${messageBox.value.length}/5000`;
});

async function analyzeMessage() {
    const message = messageBox.value.trim();
    const button = document.querySelector("button");

    if (!message) {
        alert("Please enter a message to analyze.");
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing...";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();

        if (!response.ok) {
            alert(data.error || "Something went wrong.");
            return;
        }

        document.getElementById("result").style.display = "block";

        document.getElementById("riskBadge").textContent = data.risk;
        document.getElementById("riskBadge").className = "risk-badge " + data.risk.toLowerCase();

        document.getElementById("score").textContent = data.score + "/100";
        document.getElementById("scoreFill").style.width = data.score + "%";

        const findingsList = document.getElementById("findings");
        findingsList.innerHTML = "";

        data.findings.forEach(function (finding) {
            const li = document.createElement("li");
            li.textContent = finding;
            findingsList.appendChild(li);
        });

        const urlBox = document.getElementById("urls");
        urlBox.innerHTML = "";

        if (data.urls && data.urls.length > 0) {
            data.urls.forEach(function (url) {
                const li = document.createElement("li");
                li.textContent = url;
                urlBox.appendChild(li);
            });
        } else {
            urlBox.innerHTML = "<li>No URLs detected.</li>";
        }

        document.getElementById("result").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {
        alert("Could not connect to the server. Please try again.");
    } finally {
        button.disabled = false;
        button.textContent = "Analyze Message";
    }
}