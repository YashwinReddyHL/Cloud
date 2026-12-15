
const fileInput = document.getElementById("fileInput");
const uploadButton = document.getElementById("uploadButton");
const fileList = document.getElementById("fileList");

uploadButton.addEventListener("click", async function () {

    const file = fileInput.files[0];

    if (!file) {
        alert("Please select a file first.");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadButton.disabled = true;
    uploadButton.textContent = "Uploading...";

    try {
        const response = await fetch("/files/upload", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Upload failed");
        }

        alert("File uploaded successfully!");

        fileList.innerHTML = `
            <p>${file.name}</p>
        `;

        fileInput.value = "";

    } catch (error) {
        alert("Upload failed: " + error.message);
    }

    uploadButton.disabled = false;
    uploadButton.textContent = "Upload File";
});
