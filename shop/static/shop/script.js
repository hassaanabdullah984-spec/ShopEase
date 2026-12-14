
/* ==============================
   ShopEase - JavaScript
============================== */

// Confirm before removing a product
document.addEventListener("DOMContentLoaded", function () {

    const removeForms = document.querySelectorAll(
        'form[action*="remove-from-cart"]'
    );

    removeForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const confirmed = confirm(
                "Are you sure you want to remove this product from your cart?"
            );

            if (!confirmed) {
                event.preventDefault();
            }

        });

    });

    // Automatically hide messages after 5 seconds
    const messages = document.querySelectorAll(".success, .error, .warning");

    messages.forEach(function (message) {

        setTimeout(function () {
            message.style.transition = "opacity 0.5s";
            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 500);

        }, 5000);

    });

});
