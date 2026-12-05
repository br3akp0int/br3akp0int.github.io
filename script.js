document.addEventListener("DOMContentLoaded", () => {
  const copyBtn = document.getElementById("copy-btn");
  const pgpKey = document.getElementById("pgp-key");

  if (copyBtn && pgpKey) {
    copyBtn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(pgpKey.textContent.trim());
        const originalText = copyBtn.textContent;
        copyBtn.textContent = "Copied ✓";
        copyBtn.style.borderColor = "#10b981";
        copyBtn.style.color = "#10b981";

        setTimeout(() => {
          copyBtn.textContent = originalText;
          copyBtn.style.borderColor = "";
          copyBtn.style.color = "";
        }, 2000);
      } catch (err) {
        copyBtn.textContent = "Copy Failed";
      }
    });
  }
});