import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Hybrid Admission DSS | Decision Support System",
  description:
    "Deterministic Admission Decision Support System for Nigerian Universities. Constraint-reasoning over verified JAMB brochures and institutional regulations.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
