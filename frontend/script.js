
const imageInput = document.getElementById("image-input");
const browseBtn = document.getElementById("browse-btn");
const dropArea = document.getElementById("drop-area");

const previewContainer = document.getElementById("preview-container");
const imagePreview = document.getElementById("image-preview");
const fileName = document.getElementById("file-name");
const removeImageBtn = document.getElementById("remove-image");
const analyzeBtn = document.getElementById("analyze-btn");

const emptyState = document.getElementById("empty-state");
const resultsContainer = document.getElementById("results-container");

const predictedClass = document.getElementById("predicted-class");
const confidenceText = document.getElementById("confidence");
const confidencePercent = document.getElementById("confidence-percent");
const confidenceBar = document.getElementById("confidence-bar");
const confidenceTrack = document.getElementById("confidence-track");

const originalResultImage = document.getElementById("original-result-image");
const segmentationImage = document.getElementById("segmentation-image");
const segmentationStatus = document.getElementById("segmentation-status");

const API_URL = "/predict";

let selectedFile = null;
let previewURL = null;


// RESET RESULTS
function resetResults() {
    emptyState.hidden = false;
    resultsContainer.hidden = true;

    predictedClass.textContent = "--";
    confidenceText.textContent = "Confidence: --";
    confidencePercent.textContent = "--";

    confidenceBar.style.width = "0%";
    confidenceTrack.setAttribute("aria-valuenow", "0");

    originalResultImage.removeAttribute("src");
    segmentationImage.removeAttribute("src");

    segmentationStatus.textContent = "";

    const disclaimer = document.getElementById("result-disclaimer");
    if (disclaimer) disclaimer.remove();
}


// BUTTON LOADING STATE
function setLoading(isLoading) {
    analyzeBtn.disabled = isLoading || !selectedFile;

    analyzeBtn.querySelector("span:first-child").textContent =
        isLoading ? "Analyzing MRI..." : "Analyze MRI Scan";

    analyzeBtn.querySelector(".button-arrow").textContent =
        isLoading ? "…" : "→";
}


// HANDLE UPLOADED IMAGE
function handleImage(file) {
    const allowedTypes = ["image/jpeg", "image/png"];

    if (!allowedTypes.includes(file.type)) {
        alert("Please upload a JPG, JPEG or PNG image.");
        imageInput.value = "";
        return;
    }

    if (file.size > 10 * 1024 * 1024) {
        alert("Image size must be less than 10 MB.");
        imageInput.value = "";
        return;
    }

    selectedFile = file;

    if (previewURL) {
        URL.revokeObjectURL(previewURL);
    }

    previewURL = URL.createObjectURL(file);

    imagePreview.src = previewURL;
    fileName.textContent = file.name;

    dropArea.hidden = true;
    previewContainer.hidden = false;

    resetResults();
    setLoading(false);
}


// OPEN FILE BROWSER
browseBtn.addEventListener("click", () => {
    imageInput.click();
});


// SELECT IMAGE
imageInput.addEventListener("change", (event) => {
    const file = event.target.files?.[0];

    if (file) {
        handleImage(file);
    }
});


// DRAG AND DROP
dropArea.addEventListener("dragover", (event) => {
    event.preventDefault();
    dropArea.classList.add("dragging");
});

dropArea.addEventListener("dragleave", () => {
    dropArea.classList.remove("dragging");
});

dropArea.addEventListener("drop", (event) => {
    event.preventDefault();

    dropArea.classList.remove("dragging");

    const file = event.dataTransfer.files?.[0];

    if (file) {
        handleImage(file);
    }
});


// REMOVE IMAGE
removeImageBtn.addEventListener("click", () => {
    selectedFile = null;
    imageInput.value = "";

    if (previewURL) {
        URL.revokeObjectURL(previewURL);
        previewURL = null;
    }

    imagePreview.removeAttribute("src");

    previewContainer.hidden = true;
    dropArea.hidden = false;

    resetResults();
    setLoading(false);
});


// SEND IMAGE TO FASTAPI
analyzeBtn.addEventListener("click", async () => {
    if (!selectedFile) {
        alert("Please upload an MRI image first.");
        return;
    }

    setLoading(true);

    try {
        const formData = new FormData();
        formData.append("file", selectedFile);

        const response = await fetch(API_URL, {
            method: "POST",
            body: formData
        });

        let data;

        try {
            data = await response.json();
        } catch {
            throw new Error("The server returned an unreadable response.");
        }

        if (!response.ok) {
            throw new Error(
                data.detail || `Prediction failed (HTTP ${response.status}).`
            );
        }


        // CLASSIFICATION RESULT
        const score = Math.max(
            0,
            Math.min(100, Number(data.confidence) || 0)
        );

        predictedClass.textContent =
            data.predicted_class || "Unknown";

        confidenceText.textContent =
            `Confidence: ${score.toFixed(2)}%`;

        confidencePercent.textContent =
            `${score.toFixed(1)}%`;

        confidenceBar.style.width = `${score}%`;

        confidenceTrack.setAttribute(
            "aria-valuenow",
            String(score)
        );


        // ORIGINAL MRI IMAGE
        if (previewURL) {
            originalResultImage.src = previewURL;
        }


        // U-NET SEGMENTATION OVERLAY
        segmentationImage.src =
            `data:image/png;base64,${data.segmentation_image}`;

        segmentationStatus.textContent =
            `${data.segmentation_status || "Segmentation result returned."} Mask pixels: ${data.mask_pixels ?? "—"}`;


        // SHOW RESULTS
        emptyState.hidden = true;
        resultsContainer.hidden = false;


        // EDUCATIONAL DISCLAIMER
        let disclaimer =
            document.getElementById("result-disclaimer");

        if (!disclaimer) {
            disclaimer = document.createElement("p");
            disclaimer.id = "result-disclaimer";
            disclaimer.className = "result-disclaimer";

            resultsContainer.appendChild(disclaimer);
        }

        disclaimer.textContent =
            data.disclaimer ||
            "Educational project only. This output is not a medical diagnosis.";

    } catch (error) {
        console.error("Prediction error:", error);

        alert(
            `Unable to analyze the MRI image.\n\n${error.message}`
        );

    } finally {
        setLoading(false);
    }
});
