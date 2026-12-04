const API_URL = "http://127.0.0.1:8000/api/analyze";

const fileInput = document.getElementById("resumeFile");
const uploadArea = document.getElementById("uploadArea");
const fileTitle = document.getElementById("fileTitle");
const fileSubtitle = document.getElementById("fileSubtitle");
const analyzeBtn = document.getElementById("analyzeBtn");
const errorMessage = document.getElementById("errorMessage");
const results = document.getElementById("results");

fileInput.addEventListener("change", () => {
  const file = fileInput.files[0];
  if (file) {
    fileTitle.textContent = file.name;
    fileSubtitle.textContent = "Your resume is ready to analyze";
  }
});

["dragenter", "dragover"].forEach(eventName => {
  uploadArea.addEventListener(eventName, event => {
    event.preventDefault();
    uploadArea.classList.add("dragover");
  });
});

["dragleave", "drop"].forEach(eventName => {
  uploadArea.addEventListener(eventName, event => {
    event.preventDefault();
    uploadArea.classList.remove("dragover");
  });
});

uploadArea.addEventListener("drop", event => {
  const file = event.dataTransfer.files[0];
  if (file) {
    const allowed = [".pdf", ".docx"];
    const ext = file.name.substring(file.name.lastIndexOf(".")).toLowerCase();
    if (!allowed.includes(ext)) {
      showError("Please choose a PDF or DOCX file.");
      return;
    }
    const transfer = new DataTransfer();
    transfer.items.add(file);
    fileInput.files = transfer.files;
    fileTitle.textContent = file.name;
    fileSubtitle.textContent = "Your resume is ready to analyze";
    errorMessage.textContent = "";
  }
});

function showError(message) {
  errorMessage.textContent = message;
}

function addChips(containerId, items, missing = false) {
  const container = document.getElementById(containerId);
  container.innerHTML = "";
  if (!Array.isArray(items)) items = [];
  if (!items.length) {
    container.innerHTML = '<span class="empty-note">No skills detected here.</span>';
    return;
  }
  items.forEach(item => {
    const chip = document.createElement("span");
    chip.className = missing ? "chip missing" : "chip";
    chip.textContent = item;
    container.appendChild(chip);
  });
}

function showResults(data) {
  const matchedSkills = Array.isArray(data.matched_skills) ? data.matched_skills : [];
  const missingSkills = Array.isArray(data.missing_skills) ? data.missing_skills : [];
  const suggestions = Array.isArray(data.suggestions) ? data.suggestions : [];
  const matchScore = Number.isFinite(Number(data.match_score)) ? Number(data.match_score) : 0;

  document.getElementById("score").textContent = matchScore;
  document.getElementById("scoreBar").style.width = matchScore + "%";
  document.getElementById("scoreSummary").textContent = data.summary || "Resume analysis completed.";
  document.getElementById("matchedCount").textContent = matchedSkills.length;
  document.getElementById("missingCount").textContent = missingSkills.length;

  addChips("matchedSkills", matchedSkills);
  addChips("missingSkills", missingSkills, true);

  const list = document.getElementById("suggestions");
  list.innerHTML = "";
  suggestions.forEach(suggestion => {
    const li = document.createElement("li");
    li.textContent = suggestion;
    list.appendChild(li);
  });

  results.classList.remove("hidden");
  results.scrollIntoView({ behavior: "smooth", block: "start" });
}

analyzeBtn.addEventListener("click", async () => {
  errorMessage.textContent = "";
  const file = fileInput.files[0];
  const jobDescription = document.getElementById("jobDescription").value.trim();

  if (!file) return showError("Please upload your resume first.");
  if (!jobDescription) return showError("Please paste the job description.");

  const formData = new FormData();
  formData.append("resume", file);
  formData.append("job_description", jobDescription);

  analyzeBtn.disabled = true;
  analyzeBtn.innerHTML = "Analyzing...";
  try {
    const response = await fetch(API_URL, { method: "POST", body: formData });
    let data;
    try {
      data = await response.json();
    } catch {
      throw new Error("The server returned an invalid response.");
    }
    if (!response.ok) throw new Error(data.detail || "Analysis failed. Please try again.");
    showResults(data.analysis || data);
  } catch (error) {
    showError(error.message || "Could not connect to the backend. Make sure the FastAPI server is running.");
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.innerHTML = 'Analyze resume <span>→</span>';
  }
});

document.getElementById("resetBtn").addEventListener("click", () => {
  results.classList.add("hidden");
  fileInput.value = "";
  document.getElementById("jobDescription").value = "";
  fileTitle.textContent = "Choose your resume";
  fileSubtitle.textContent = "Drag and drop your file here, or browse";
  window.scrollTo({ top: 0, behavior: "smooth" });
});
