const generateBtn = document.getElementById("generateBtn");
const downloadBtn = document.getElementById("downloadBtn");
const historyBtn = document.getElementById("historyBtn");
// Store generated files for download later
let generatedHTML = "";
let generatedCSS = "";
let generatedJS = "";

generateBtn.addEventListener("click", generateWebsite);
downloadBtn.addEventListener("click", downloadWebsite);
historyBtn.addEventListener("click", () => {

    window.open("/history", "_blank");

});
async function generateWebsite() {

    const websiteName = document.getElementById("websiteName").value.trim();

    const websiteType = document.querySelector("select").value;

    const description = document.querySelector("textarea").value.trim();

    if (websiteName === "") {

    alert("Please enter website name.");

    return;

}

if (description === "") {

    alert("Please enter your website description.");

    return;

}

    // Get iframe
    const frame = document.getElementById("previewFrame");
    const placeholder = document.getElementById("previewPlaceholder");
    placeholder.style.display = "none";
    frame.style.display = "block";
    // Loading Screen
    const loadingHTML = `
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body{
                display:flex;
                justify-content:center;
                align-items:center;
                height:100vh;
                font-family:Arial,sans-serif;
                background:#f5f5f5;
            }
            h2{
                color:#2563eb;
            }
        </style>
    </head>
    <body>
        <h2>🚀 Generating Website...</h2>
    </body>
    </html>
    `;

    frame.src = URL.createObjectURL(
        new Blob([loadingHTML], { type: "text/html" })
    );

    try {

        const response = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({

    websiteName,

    websiteType,

    description

})
        });
       const data = await response.json();

// Check for backend errors FIRST
if (data.error) {

    frame.src = URL.createObjectURL(
        new Blob([`
        <h2 style="color:red;text-align:center;margin-top:100px;">
            ${data.error}
        </h2>
        `], { type: "text/html" })
    );

    return;
}

let html = data.html || "";
let css = data.css || "";
let js = data.js || "";

html = html.replace(/```html/g, "");
html = html.replace(/```/g, "");

        // Store generated files
        generatedHTML = data.html;
        generatedCSS = data.css;
        generatedJS = data.js;

        // Remove duplicate HTML tags if Gemini returns full HTML
        let bodyContent = generatedHTML
            .replace(/<!DOCTYPE html>/gi, "")
            .replace(/<html[^>]*>/gi, "")
            .replace(/<\/html>/gi, "")
            .replace(/<head>[\s\S]*?<\/head>/gi, "")
            .replace(/<body[^>]*>/gi, "")
            .replace(/<\/body>/gi, "");

        // Combine HTML + CSS + JS for preview
        const previewHTML = `
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
${generatedCSS}
</style>
</head>

<body>

${bodyContent}

<script>
${generatedJS}
</script>

</body>
</html>
`;

        const blob = new Blob(
            [previewHTML],
            { type: "text/html" }
        );

        const url = URL.createObjectURL(blob);

        frame.src = url;

    }
    catch (error) {
        placeholder.style.display = "block";
        frame.style.display = "none";
        frame.src = URL.createObjectURL(
            new Blob([`
            <h2 style="color:red;text-align:center;margin-top:100px;">
                Failed to generate website.
            </h2>

            <p style="text-align:center;">
                ${error}
            </p>
            `], { type: "text/html" })
        );

    }

}
async function downloadWebsite() {

    if (generatedHTML === "") {
        alert("Please generate a website first.");
        return;
    }

    try {

        const response = await fetch("/download", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                html: generatedHTML,
                css: generatedCSS,
                js: generatedJS
            })

        });

        const blob = await response.blob();

        const url = window.URL.createObjectURL(blob);

        const a = document.createElement("a");

        a.href = url;
        a.download = "AI_Website.zip";

        document.body.appendChild(a);

        a.click();

        a.remove();

        window.URL.revokeObjectURL(url);

    }
    catch (error) {

        alert("Download failed.");

        console.log(error);

    }

}