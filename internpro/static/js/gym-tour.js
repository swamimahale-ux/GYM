const preview = document.getElementById("imagePreview");
const previewImg = document.getElementById("previewImg");

let hoverTimer = null;
let currentImageSrc = null;

document.querySelectorAll(".photo img").forEach(img => {

  img.addEventListener("mouseenter", () => {
    // If this image is already shown, do nothing
    if (img.src === currentImageSrc) return;

    // Clear any previous timer
    clearTimeout(hoverTimer);

    hoverTimer = setTimeout(() => {
      currentImageSrc = img.src;
      previewImg.src = img.src;
      preview.classList.add("show");
    }, 500); // delay
  });

});

// Close preview only when mouse leaves ALL images
document.addEventListener("mousemove", (e) => {
  const isHoveringImage = e.target.closest(".photo");

  if (!isHoveringImage) {
    clearTimeout(hoverTimer);
    hoverTimer = null;
    currentImageSrc = null;
    preview.classList.remove("show");
  }
});