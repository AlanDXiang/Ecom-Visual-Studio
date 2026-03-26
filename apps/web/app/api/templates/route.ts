import { NextRequest, NextResponse } from "next/server";

const API_BASE_URL = process.env.ECOM_API_BASE_URL ?? "http://127.0.0.1:8000";

export async function GET(request: NextRequest) {
  const category = request.nextUrl.searchParams.get("category");
  const templateType = request.nextUrl.searchParams.get("template_type");
  const enabled = request.nextUrl.searchParams.get("enabled");
  const url = new URL(`${API_BASE_URL}/api/templates`);
  if (category) {
    url.searchParams.set("category", category);
  }
  if (templateType) {
    url.searchParams.set("template_type", templateType);
  }
  if (enabled) {
    url.searchParams.set("enabled", enabled);
  }

  try {
    const response = await fetch(url.toString(), {
      cache: "no-store",
      headers: { Accept: "application/json" },
    });
    const data = await response.json().catch(() => ({ detail: "Invalid API response" }));
    return NextResponse.json(data, { status: response.status });
  } catch {
    return NextResponse.json({ detail: "Failed to fetch templates" }, { status: 500 });
  }
}
