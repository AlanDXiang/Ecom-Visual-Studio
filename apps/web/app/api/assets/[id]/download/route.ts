import { NextRequest } from "next/server";

const API_BASE_URL = process.env.ECOM_API_BASE_URL ?? "http://127.0.0.1:8000";

type RouteContext = {
  params: Promise<{ id: string }>;
};

export async function GET(_request: NextRequest, context: RouteContext) {
  const { id } = await context.params;
  return Response.redirect(`${API_BASE_URL}/api/assets/${id}/download`, 302);
}
