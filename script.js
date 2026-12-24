
const generateBtn = document.getElementById("generateBtn");

generateBtn.addEventListener("click", generateWebsite);

function generateWebsite() {

    const websiteType = document.querySelector("select").value;

    const theme = document.querySelector("input[name='theme']:checked");

    const description = document.querySelector("textarea").value;

    if(description === "")
    {
        alert("Please enter website description.");
        return;
    }

    const preview = document.querySelector(".preview-box");

    preview.innerHTML = `
        <h3>Generating...</h3>
        <p>Please wait while AI creates your website.</p>
    `;

}
