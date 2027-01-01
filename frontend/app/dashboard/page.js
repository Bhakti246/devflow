"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { apiGet } from "../api";
import Link from "next/link";

export default function Dashboard() {
  const [projects, setProjects] = useState([]);
  const router = useRouter();

  useEffect(() => {
    apiGet("/projects/")
      .then((data) => setProjects(data.results))
      .catch(() => router.push("/"));
  }, [router]);

  function logout() {
    localStorage.removeItem("access");
    router.push("/");
  }

  return (
    <main style={{ maxWidth: 600, margin: "40px auto" }}>
      <h1>My Projects</h1>
      <button onClick={logout}>Log out</button>
      {projects.map((p) => (
        <div key={p.id}>
          <h3><Link href={`/board?project=${p.id}`}>{p.name} →</Link></h3>
          <p>{p.description}</p>
        </div>
      ))}
    </main>
  );
}