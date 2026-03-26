import { NextRequest, NextResponse } from "next/server";

const API_BASE_URL = process.env.ECOM_API_BASE_URL ?? "http://127.0.0.1:8000";

export async function GET(request: NextRequest) {
  const assetType = request.nextUrl.searchParams.get("asset_type");
  const url = new URL(`${API_BASE_URL}/api/assets`);
  if (assetType) {
    url.searchParams.set("asset_type", assetType);
  }

  try {
    const response = await fetch(url.toString(), {
      cache: "no-store",
      headers: { Accept: "application/json" },
    });
    const data = await response.json().catch(() => ({ detail: "Invalid API response" }));
    return NextResponse.json(data, { status: response.status });
  } catch {
    return NextResponse.json({ detail: "Failed to fetch assets" }, { status: 500 });
  }
}
