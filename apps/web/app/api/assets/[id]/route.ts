import { NextRequest, NextResponse } from "next/server";

const API_BASE_URL = process.env.ECOM_API_BASE_URL ?? "http://127.0.0.1:8000";

type RouteContext = {
  params: Promise<{ id: string }>;
};

export async function GET(_request: NextRequest, context: RouteContext) {
  const { id } = await context.params;
  try {
    const response = await fetch(`${API_BASE_URL}/api/assets/${id}`, {
      cache: "no-store",
      headers: { Accept: "application/json" },
    });
    const data = await response.json().catch(() => ({ detail: "Invalid API response" }));
    return NextResponse.json(data, { status: response.status });
  } catch {
    return NextResponse.json({ detail: "Failed to fetch asset" }, { status: 500 });
  }
}
