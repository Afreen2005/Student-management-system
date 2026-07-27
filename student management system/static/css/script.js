// Delete confirmation
function confirmDelete() {
    return confirm("Are you sure you want to delete this student?");
}

// Form Validation
function validateForm() {

    let name = document.getElementById("name").value;
    let age = document.getElementById("age").value;
    let email = document.getElementById("email").value;
    let phone = document.getElementById("phone").value;

    if (name.trim() === "") {
        alert("Please enter student name");
        return false;
    }

    if (age <= 0 || age === "") {
        alert("Please enter a valid age");
        return false;
    }

    let emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!emailPattern.test(email)) {
        alert("Please enter a valid email");
        return false;
    }

    if (phone.length != 10 || isNaN(phone)) {
        alert("Phone number must contain exactly 10 digits");
        return false;
    }

    return true;
}

window.onload = function () {
    console.log("Student Management System Loaded Successfully");
};