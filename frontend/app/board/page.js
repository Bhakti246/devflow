"use client";
import { Suspense, useCallback, useEffect, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import Link from "next/link";
import { apiGet, apiSend } from "../api";

function Board() {
  const project = useSearchParams().get("project");
  const [issues, setIssues] = useState([]);
  const [title, setTitle] = useState("");
  const router = useRouter();

  const load = useCallback(() => {
    apiGet(`/issues/?project=${project}`)
      .then((data) => setIssues(data.results))
      .catch(() => router.push("/"));
  }, [project, router]);

  useEffect(() => { load(); }, [load]);

  async function addIssue(e) {
    e.preventDefault();
    if (!title.trim()) return;
    await apiSend("/issues/", "POST", { project, title });
    setTitle("");
    load();
  }

  async function toggle(issue) {
    await apiSend(`/issues/${issue.id}/`, "PATCH", { is_open: !issue.is_open });
    load();
  }

  return (
    <main style={{ maxWidth: 700, margin: "40px auto", padding: 16 }}>
      <Link href="/dashboard">← Projects</Link>
      <h1>Issue Board</h1>
      <form onSubmit={addIssue}>
        <input placeholder="New issue title" value={title}
               onChange={(e) => setTitle(e.target.value)} />
        <button>Add</button>
      </form>
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
        {[true, false].map((open) => (
          <section key={String(open)}>
            <h2>{open ? "Open" : "Closed"}</h2>
            {issues.filter((i) => i.is_open === open).map((i) => (
              <div key={i.id} style={{ border: "1px solid gray", padding: 8, marginBottom: 8 }}>
                <p>{i.title} ({i.priority})</p>
                <button onClick={() => toggle(i)}>{open ? "Close" : "Reopen"}</button>
              </div>
            ))}
          </section>
        ))}
      </div>
    </main>
  );
}

export default function Page() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <Board />
    </Suspense>
  );
}