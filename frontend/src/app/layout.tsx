import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "UniAdmission NG | Nigerian University Admission Guidance & Eligibility",
  description:
    "Check whether your JAMB score, subject combination, and WAEC/NECO results meet official requirements for your preferred Nigerian university and course.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <head>
        <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=5" />
        <meta name="color-scheme" content="light dark" />
      </head>
      <body>{children}</body>
    </html>
  );
}
