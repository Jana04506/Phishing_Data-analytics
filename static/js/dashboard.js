// =======================================
// PHISHGUARD DASHBOARD
// =======================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("PhishGuard Dashboard Loaded");

    animateCounters();

    animateCards();

    setupThemeToggle();

    setupNotifications();

    setupSidebarHighlight();

});


// =======================================
// ANIMATED COUNTERS
// =======================================

function animateCounters() {

    const counters = document.querySelectorAll("h2");

    counters.forEach(counter => {

        const text = counter.innerText.replace("%", "");

        const target = parseFloat(text);

        if (isNaN(target)) return;

        let current = 0;

        const increment = target / 80;

        function updateCounter() {

            current += increment;

            if (current < target) {

                if (counter.innerText.includes("%")) {
                    counter.innerHTML = current.toFixed(1) + "%";
                } else {
                    counter.innerHTML = Math.floor(current).toLocaleString();
                }

                requestAnimationFrame(updateCounter);

            } else {

                if (counter.innerText.includes("%")) {
                    counter.innerHTML = target + "%";
                } else {
                    counter.innerHTML = target.toLocaleString();
                }

            }

        }

        updateCounter();

    });

}


// =======================================
// CARD ANIMATION
// =======================================

function animateCards() {

    const cards = document.querySelectorAll(".dashboard-card");

    cards.forEach((card, index) => {

        card.style.opacity = "0";

        card.style.transform = "translateY(40px)";

        setTimeout(() => {

            card.style.transition = "0.6s ease";

            card.style.opacity = "1";

            card.style.transform = "translateY(0px)";

        }, index * 150);

    });

}


// =======================================
// DARK / LIGHT MODE
// =======================================

function setupThemeToggle() {

    const button = document.querySelector(".theme-btn");

    if (!button) return;

    button.addEventListener("click", function () {

        document.body.classList.toggle("light-mode");

        const icon = button.querySelector("i");

        if (document.body.classList.contains("light-mode")) {

            icon.className = "bi bi-sun-fill";

        } else {

            icon.className = "bi bi-moon-stars-fill";

        }

    });

}


// =======================================
// NOTIFICATION BUTTON
// =======================================

function setupNotifications() {

    const button = document.querySelector(".notification-btn");

    if (!button) return;

    button.addEventListener("click", function () {

        alert(
            "🛡️ No new phishing threats detected.\n\nSystem Status: Secure"
        );

    });

}


// =======================================
// ACTIVE SIDEBAR
// =======================================

function setupSidebarHighlight() {

    const links = document.querySelectorAll(".sidebar a");

    links.forEach(link => {

        if (link.href === window.location.href) {

            link.classList.add("active");

        }

    });

}


// =======================================
// RIPPLE BUTTON EFFECT
// =======================================

document.addEventListener("click", function (e) {

    if (!e.target.classList.contains("btn")) return;

    const ripple = document.createElement("span");

    ripple.className = "ripple";

    e.target.appendChild(ripple);

    const rect = e.target.getBoundingClientRect();

    ripple.style.left = (e.clientX - rect.left) + "px";

    ripple.style.top = (e.clientY - rect.top) + "px";

    setTimeout(() => {

        ripple.remove();

    }, 600);

});


// =======================================
// SCROLL TO TOP
// =======================================

window.addEventListener("scroll", function () {

    if (window.scrollY > 300) {

        document.body.classList.add("scrolled");

    } else {

        document.body.classList.remove("scrolled");

    }

});


// =======================================
// PAGE LOADER
// =======================================

window.onload = function () {

    document.body.classList.add("loaded");

};


// =======================================
// FUTURE FEATURES
// =======================================

// Live Threat Feed

// Export Dashboard

// Download PDF

// Search

// AI Risk Prediction

// Dark Web Monitoring