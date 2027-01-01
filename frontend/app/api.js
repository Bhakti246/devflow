export const API = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8001/api";

export async function apiGet(path) {
  const res = await fetch(`${API}${path}`, {
    headers: { Authorization: `Bearer ${localStorage.getItem("access")}` },
  });
  if (!res.ok) throw new Error(res.status);
  return res.json();
}

export async function apiSend(path, method, body) {
  const res = await fetch(`${API}${path}`, {
    method,
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${localStorage.getItem("access")}`,
    },
    body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(res.status);
  return res.json();
}