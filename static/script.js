document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("bill-form");
  const units = document.getElementById("units");
  if (form && units) {
    form.addEventListener("submit", (event) => {
      const value = Number(units.value);
      if (!Number.isFinite(value) || value < 1 || value > 5000) {
        event.preventDefault();
        units.setCustomValidity("Enter a number between 1 and 5,000 units.");
        units.reportValidity();
      } else {
        units.setCustomValidity("");
      }
    });
    units.addEventListener("input", () => units.setCustomValidity(""));
  }
});
