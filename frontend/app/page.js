"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { API } from "./api";

export default function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const router = useRouter();

  async function login(e) {
    e.preventDefault();
    setError("");
    try {
      const res = await fetch(`${API}/auth/login/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password }),
      });
      if (!res.ok) return setError("Wrong username or password");
      const data = await res.json();
      localStorage.setItem("access", data.access);
      router.push("/dashboard");
    } catch {
      setError("Cannot reach the server");
    }
  }

  return (
    <main style={{ maxWidth: 320, margin: "80px auto" }}>
      <h1>DevFlow</h1>
      <form onSubmit={login} style={{ display: "grid", gap: 12 }}>
        <input placeholder="Username" value={username}
               onChange={(e) => setUsername(e.target.value)} />
        <input type="password" placeholder="Password" value={password}
               onChange={(e) => setPassword(e.target.value)} />
        <button>Log in</button>
      </form>
      <p>{error}</p>
    </main>
  );
}