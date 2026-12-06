// All calls to the backend go through here. See README.md for the API reference.

async function request(method, url, body) {
  const res = await fetch(url, {
    method,
    headers: { "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(typeof err.detail === "string" ? err.detail : `Request failed (${res.status})`);
  }
  return res.status === 204 ? null : res.json();
}

export const listTodos = () => request("GET", "/api/todos");
export const createTodo = (text) => request("POST", "/api/todos", { text });
export const updateTodo = (id, changes) => request("PATCH", `/api/todos/${id}`, changes);
export const deleteTodo = (id) => request("DELETE", `/api/todos/${id}`);
