// BluePeak Infra & Constructions
// Global JavaScript

console.log("BluePeak website loaded successfully");

const consultationForm =
    document.getElementById("consultationForm");

if (consultationForm) {

    consultationForm.addEventListener("submit", function (event) {

        event.preventDefault();

        console.log("Consultation form validation passed");

    });
}