const messages = document.getElementById("messages");
const form = document.getElementById("chat-form");
const input = document.getElementById("chat-input");

const scheme = location.protocol === "https:" ? "wss" : "ws";
const socket = new WebSocket(`${scheme}://${location.host}/ws`);

socket.addEventListener("message", (event) => {
  const { author, text } = JSON.parse(event.data);
  const line = document.createElement("div");
  const name = document.createElement("strong");
  name.textContent = `${author}: `;
  line.append(name, text);
  messages.append(line);
  messages.scrollTop = messages.scrollHeight;
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  socket.send(input.value);
  input.value = "";
});
