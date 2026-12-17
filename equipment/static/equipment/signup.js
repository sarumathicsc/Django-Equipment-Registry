// Get the first password field
const password1 = document.getElementById("id_password1");

// Get the second password field
const password2 = document.getElementById("id_password2");

// Get both eye icons
const toggle1 = document.getElementById("togglePassword1");
const toggle2 = document.getElementById("togglePassword2");

// Function to toggle password visibility
function toggleVisibility(passwordInput, eyeIcon) {

    if (passwordInput.type === "password") {
        passwordInput.type = "text";
        eyeIcon.textContent = "🙈";
    } else {
        passwordInput.type = "password";
        eyeIcon.textContent = "👁️";
    }
}

// Add click events
toggle1.addEventListener("click", function () {
    toggleVisibility(password1, toggle1);
});

toggle2.addEventListener("click", function () {
    toggleVisibility(password2, toggle2);
});