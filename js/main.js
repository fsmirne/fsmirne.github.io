document.addEventListener("DOMContentLoaded", function () {
  // Dynamic copyright year
  var yearEl = document.getElementById("footer-year");
  if (yearEl) {
    yearEl.textContent = new Date().getFullYear();
  }

  // Mobile navigation toggle
  var navToggle = document.querySelector(".nav-toggle");
  var navLinks = document.querySelector(".nav-links");
  if (navToggle && navLinks) {
    navToggle.addEventListener("click", function () {
      var expanded = navToggle.getAttribute("aria-expanded") === "true";
      navToggle.setAttribute("aria-expanded", String(!expanded));
      navLinks.classList.toggle("open", !expanded);
    });
  }

  // Hypercube output showcase tabs
  var hcShowcase = document.querySelector("[data-hc-showcase]");
  if (hcShowcase) {
    var hcTabs = hcShowcase.querySelectorAll("[data-hc-tab]");
    var hcPanels = hcShowcase.querySelectorAll("[data-hc-panel]");
    hcTabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var target = tab.getAttribute("data-hc-tab");
        hcTabs.forEach(function (t) {
          var isActive = t === tab;
          t.classList.toggle("active", isActive);
          t.setAttribute("aria-selected", String(isActive));
        });
        hcPanels.forEach(function (p) {
          p.classList.toggle("active", p.getAttribute("data-hc-panel") === target);
        });
      });
    });
  }

  // Background photography crossfade carousel
  var layers = document.querySelectorAll(".bg-layer");
  if (layers.length >= 2) {
    var scriptEl = document.querySelector("script[src*='js/main.js']");
    var src = scriptEl ? scriptEl.getAttribute("src") : "js/main.js";
    var basePath = src.substring(0, src.lastIndexOf("js/"));
    var imageNames = [
      "background1.jpg",
      "background2.jpg",
      "background3.jpg",
      "background4.jpg",
      "background5.jpg",
    ];
    var images = imageNames.map(function (name) {
      return basePath + "img/backgrounds/" + name;
    });

    var currentIndex = 0;
    var activeLayer = 0;
    var timer = null;
    var dots = document.querySelectorAll(".bg-dot");

    function updateDots(index) {
      dots.forEach(function (dot, i) {
        dot.classList.toggle("active", i === index);
        dot.setAttribute("aria-current", i === index ? "true" : "false");
      });
    }

    function showImage(index) {
      if (index === currentIndex && layers[activeLayer].style.backgroundImage) {
        return;
      }
      var nextLayer = activeLayer === 0 ? 1 : 0;
      layers[nextLayer].style.backgroundImage = "url('" + images[index] + "')";
      layers[nextLayer].classList.add("active");
      layers[activeLayer].classList.remove("active");
      activeLayer = nextLayer;
      currentIndex = index;
      updateDots(index);
    }

    function advance(delta) {
      var next = (currentIndex + delta + images.length) % images.length;
      showImage(next);
      resetTimer();
    }

    function resetTimer() {
      clearInterval(timer);
      timer = setInterval(function () {
        advance(1);
      }, 25000);
    }

    // Initialize first layer
    layers[0].style.backgroundImage = "url('" + images[0] + "')";
    layers[0].classList.add("active");
    updateDots(0);

    var prevBtn = document.querySelector("[data-bg-prev]");
    var nextBtn = document.querySelector("[data-bg-next]");
    if (prevBtn) {
      prevBtn.addEventListener("click", function () {
        advance(-1);
      });
    }
    if (nextBtn) {
      nextBtn.addEventListener("click", function () {
        advance(1);
      });
    }

    dots.forEach(function (dot, i) {
      dot.addEventListener("click", function () {
        showImage(i);
        resetTimer();
      });
    });

    resetTimer();
  }
});
