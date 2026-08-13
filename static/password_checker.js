const passwordInput = document.getElementById("password");
const strengthProgress = document.getElementById("strength-progress");
const strengthLabel = document.getElementById("strength-label");


// Update the strength bar based on Python's result
function updateStrength(result) {

    if (!result) {
        strengthProgress.style.width = "0%";
        return;
    }

    if (result.startsWith("Weak")) {
        strengthProgress.style.width = "5%";
    } else if (result.startsWith("Medium")) {
        strengthProgress.style.width = "66%";
    } else if (result.startsWith("Strong")) {
        strengthProgress.style.width = "100%";
    }
}

// Move the bar while the user types
passwordInput.addEventListener("input", function () {
    const length = passwordInput.value.length;

    if (length === 0) {
        strengthProgress.style.width = "0%";
        strengthLabel.textContent = "Not checked";
    } else if (length < 12) {
        strengthProgress.style.width = "3%";
        strengthLabel.textContent = "Weak";
    } else {
        strengthProgress.style.width = "50%";
        strengthLabel.textContent = "Checking...";
    }
});

// Update the strength bar when the page loads
const result = strengthLabel.textContent.trim();

if (result !== "Not checked") {
    updateStrength(result);
}