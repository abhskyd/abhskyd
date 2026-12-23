import localFont from "next/font/local";
import "./theme.css";

const sans = localFont({
  src: "../node_modules/next/dist/next-devtools/server/font/geist-latin.woff2",
  weight: "100 900",
  variable: "--sans",
});
const mono = localFont({
  src: "../node_modules/next/dist/next-devtools/server/font/geist-mono-latin.woff2",
  weight: "100 900",
  variable: "--mono",
});
export const metadata = {
  title: "Abhishek Yadav | Software Developer",
  description:
    "Abhishek Yadav builds developer tools and explores AI, web development, systems engineering, and blockchain.",
};
export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={sans.variable + " " + mono.variable}>
      <body>{children}</body>
    </html>
  );
}
