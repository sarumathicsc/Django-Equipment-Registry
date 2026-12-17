
// Get the password input field
const passwordInput = document.getElementById("id_password");

// Get the eye icon
const togglePassword = document.getElementById("togglePassword");

// Add click event to the eye icon
togglePassword.addEventListener("click", function () {

    // Check the current password field type
    if (passwordInput.type === "password") {

        // Show the password
        passwordInput.type = "text";

        // Change the eye icon
        togglePassword.textContent = "🙈";

    } else {

        // Hide the password
        passwordInput.type = "password";

        // Change the eye icon back
        togglePassword.textContent = "👁️";
    }
});


// Get the login form
const loginForm = document.getElementById("loginForm");

// Get username field
const usernameInput = document.getElementById("id_username");

// Get error message area
const formError = document.getElementById("formError");

// Handle form submission
loginForm.addEventListener("submit", function (event) {

    // Get entered values
    const username = usernameInput.value.trim();
    const password = passwordInput.value;

    // Clear previous error
    formError.textContent = "";

    // Check username
    if (username === "") {
        event.preventDefault();
        formError.textContent = "Please enter your username.";
        usernameInput.focus();
        return;
    }

    // Check password
    if (password === "") {
        event.preventDefault();
        formError.textContent = "Please enter your password.";
        passwordInput.focus();
        return;
    }

    // Check password length
    if (password.length < 6) {
        event.preventDefault();
        formError.textContent = "Password must contain at least 6 characters.";
        passwordInput.focus();
        return;
    }

});
