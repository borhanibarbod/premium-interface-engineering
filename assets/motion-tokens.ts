// Original starting points. Motion durations are seconds; WAAPI/CSS use ms.
export const ease = {
  responsive: [0.2, 0.8, 0.2, 1],
  enter: [0.16, 1, 0.3, 1],
  exit: [0.4, 0, 1, 1],
  layout: [0.4, 0, 0.2, 1],
} satisfies Record<string, [number, number, number, number]>;
export const seconds = {
  quick: 0.14, control: 0.2, layout: 0.28, enter: 0.26, exit: 0.15, emphasis: 0.44,
};
export const spring = {
  control: { type: "spring", stiffness: 500, damping: 40, mass: 1 },
  layout: { type: "spring", stiffness: 350, damping: 36, mass: 1 },
  reveal: { type: "spring", stiffness: 240, damping: 30, mass: 1 },
} as const;
