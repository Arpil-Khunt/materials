// English Mastery — adds an "On this page" list under each page title and marks
// exercise / answer headings so the theme can style them.
(function () {
  function build() {
    var main = document.querySelector("#mdbook-content main, #content main, .content main");
    if (!main) return;
    main.querySelectorAll("h3").forEach(function (h) {
      var s = h.textContent.trim();
      if (/^Exercise /.test(s)) h.classList.add("exercise");
      else if (/^Answers to /.test(s)) h.classList.add("answer");
    });
    if (/print\.html$/.test(location.pathname) || main.querySelector(".page-toc")) return;
    var h1 = main.querySelector("h1");
    var headings = main.querySelectorAll("h2[id]");
    if (!h1 || headings.length < 3) return;
    var nav = document.createElement("nav");
    nav.className = "page-toc";
    var title = document.createElement("p");
    title.className = "page-toc-title";
    title.textContent = "On this page";
    nav.appendChild(title);
    var list = document.createElement("ul");
    headings.forEach(function (h) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = "#" + h.id;
      a.textContent = h.textContent.trim();
      li.appendChild(a);
      list.appendChild(li);
    });
    nav.appendChild(list);
    h1.insertAdjacentElement("afterend", nav);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build);
  else build();
})();
