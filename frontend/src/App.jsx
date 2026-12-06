import { useEffect, useState } from "react";
import { listTodos, createTodo, updateTodo, deleteTodo } from "./api.js";

export default function App() {
  const [todos, setTodos] = useState([]);
  const [text, setText] = useState("");
  const [error, setError] = useState("");

  // Run an API call, then reload the list from the server.
  async function run(action) {
    try {
      setError("");
      await action();
      setTodos(await listTodos());
    } catch (e) {
      setError(e.message);
    }
  }

  useEffect(() => {
    run(() => Promise.resolve());
  }, []);

  function handleAdd(e) {
    e.preventDefault();
    if (!text.trim()) return;
    setText(""); // clear right away so anything typed next isn't wiped
    run(() => createTodo(text));
  }

  return (
    <main>
      <h1>Todos</h1>

      <form onSubmit={handleAdd}>
        <input
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="What needs doing?"
        />
        <button type="submit">Add</button>
      </form>

      {error && <p className="error">{error}</p>}

      <ul>
        {todos.map((todo) => (
          <li key={todo.id} className={todo.done ? "done" : ""}>
            <input
              type="checkbox"
              checked={todo.done}
              onChange={() => run(() => updateTodo(todo.id, { done: !todo.done }))}
            />
            <span>{todo.text}</span>
            <button onClick={() => run(() => deleteTodo(todo.id))}>Delete</button>
          </li>
        ))}
      </ul>
    </main>
  );
}
