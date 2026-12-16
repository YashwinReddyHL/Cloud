
const fileInput = document.getElementById("fileInput");
const uploadButton = document.getElementById("uploadButton");
const fileList = document.getElementById("fileList");


// Convert file size into readable format
function formatFileSize(bytes) {

    if (bytes < 1024) {
        return bytes + " B";
    }

    if (bytes < 1024 * 1024) {
        return (bytes / 1024).toFixed(2) + " KB";
    }

    if (bytes < 1024 * 1024 * 1024) {
        return (bytes / (1024 * 1024)).toFixed(2) + " MB";
    }

    return (bytes / (1024 * 1024 * 1024)).toFixed(2) + " GB";
}


// Fetch uploaded files from Controller
async function loadFiles() {

    try {

        const response = await fetch("/files/list");

        if (!response.ok) {
            throw new Error("Unable to retrieve uploaded files");
        }

        const result = await response.json();

        fileList.innerHTML = "";

        if (result.files.length === 0) {
            fileList.textContent = "No files uploaded yet.";
            return;
        }

        result.files.forEach(file => {

            const fileItem = document.createElement("div");

            const filename = document.createElement("p");
            filename.textContent = "Filename: " + file.original_filename;

            const size = document.createElement("p");
            size.textContent = "Size: " + formatFileSize(file.file_size);

            const storage = document.createElement("p");
            storage.textContent = "Storage: " + file.storage_node;

            const uploadTime = document.createElement("p");
            uploadTime.textContent = "Uploaded: " + file.upload_time + " UTC";

            fileItem.appendChild(filename);
            fileItem.appendChild(size);
            fileItem.appendChild(storage);
            fileItem.appendChild(uploadTime);

            fileList.appendChild(fileItem);

        });

    } catch (error) {

        console.error("File loading error:", error);
        fileList.textContent = "Unable to load uploaded files.";

    }
}


// Upload selected file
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

        fileInput.value = "";

        await loadFiles();

    } catch (error) {

        alert("Upload failed: " + error.message);

    }

    uploadButton.disabled = false;
    uploadButton.textContent = "Upload File";

});


// Load existing files when dashboard opens
loadFiles();
