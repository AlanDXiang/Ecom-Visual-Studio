import { NextRequest, NextResponse } from "next/server";

const API_BASE_URL = process.env.ECOM_API_BASE_URL ?? "http://127.0.0.1:8000";

export async function POST(request: NextRequest) {
  try {
    const incoming = await request.formData();
    const formData = new FormData();
    const file = incoming.get("file");
    if (file) {
      formData.append("file", file);
    }

    const response = await fetch(`${API_BASE_URL}/api/assets/upload`, {
      method: "POST",
      body: formData,
      cache: "no-store",
    });

    const data = await response.json().catch(() => ({ detail: "Invalid API response" }));
    return NextResponse.json(data, { status: response.status });
  } catch {
    return NextResponse.json({ detail: "Failed to upload asset" }, { status: 500 });
  }
}
