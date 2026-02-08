// 初始化 CodeMirror
var editor;
window.onload = function() {
  editor = CodeMirror.fromTextArea(document.getElementById("code"), {
    mode: "python",
    lineNumbers: true,
    theme: "eclipse",
    indentUnit: 4,
    tabSize: 4,
    lineWrapping: true
  });
};

// Run 按鈕事件
function runCode() {
  const code = editor.getValue();

  fetch("/run/", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ code: code })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("output").innerText =
      "STDOUT:\n" + (data.stdout || "") +
      "\nSTDERR:\n" + (data.stderr || "");
  })
  .catch(err => {
    document.getElementById("output").innerText = "Error:\n" + err;
  });
}
