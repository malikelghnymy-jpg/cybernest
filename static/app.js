document.getElementById("show")?.addEventListener("change", e => {
  document.querySelectorAll("input[name^=password]").forEach(i => i.type = e.target.checked ? "text" : "password");
});
const quiz = document.getElementById("quiz");
quiz?.addEventListener("change", () => document.getElementById("bar").value = quiz.querySelectorAll(":checked").length);
