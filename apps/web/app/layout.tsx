import "./globals.css";
import Link from "next/link";
import type { ReactNode } from "react";

export const metadata = {
  title: "Ecom Visual Studio",
  description: "AI 商品内容生成工作台",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="zh-CN">
      <body>
        <main>
          <div className="shell">
            <div className="button-row" style={{ marginBottom: 20 }}>
              <Link href="/" className="button secondary">
                工作台
              </Link>
              <Link href="/tasks/new" className="button secondary">
                新建任务
              </Link>
              <Link href="/tasks/task_0001" className="button secondary">
                任务详情
              </Link>
            </div>
            {children}
          </div>
        </main>
      </body>
    </html>
  );
}

