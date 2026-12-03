// Tailwind CSS v3 drop-in theme extension (compatible with shadcn/ui & Next.js)
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        display: ["'Fraunces'", "'70s Display'", "serif"],
        sans: ["'Work Sans'", "system-ui", "sans-serif"],
        mono: ["'Space Mono'", "ui-monospace", "monospace"],
      },
      colors: {
        canvas: "#FDF6E9",
        surface: "#F5E4C3",
        ink: "#2B1B12",
        accent: "#C2410C",
        muted: "#7C5A43",
      },
      borderRadius: {
        brand: "18px",
      },
    },
  },
};
